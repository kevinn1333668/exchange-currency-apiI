from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from project.app.api.models.user import *
from project.app.api.schemas.schemas import CreateUser
from project.app.backend.db_depends import get_db
from project.app.core.security import create_access_token
from project.app.core.logging_config import get_logger

from typing import  Annotated
from passlib.context import CryptContext
from dotenv import load_dotenv


from datetime import timedelta

load_dotenv()

logger = get_logger()

router = APIRouter(prefix="/auth", tags=["auth"])
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/register/", status_code=status.HTTP_201_CREATED)
async def register_user(db: Annotated[AsyncSession, Depends(get_db)], create_user: CreateUser):
    user = await db.scalar(select(User).where(User.username == create_user.username))

    if user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with that username already exists.",
        )

    new_user = User(username=create_user.username, hashed_password=bcrypt_context.hash(create_user.password))
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    logger.info("Create user: {}", new_user.username)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "transaction": 'Successful',
    }


async def  authenticate_user(db: Annotated[AsyncSession, Depends(get_db)], username: str, password: str):
    user = await db.scalar(select(User).where(User.username == username))
    if not user or not bcrypt_context.verify(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    logger.info("Authenticate user: {}", user.username)

    return user


@router.post('/login/', status_code=status.HTTP_200_OK)
async def login(db: Annotated[AsyncSession, Depends(get_db)], form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = await authenticate_user(db=db, username=form_data.username, password=form_data.password)
    token = await create_access_token(user.id, user.username, expires_delta=timedelta(minutes=30))

    return {
        'access_token': token,
        'token_type': 'bearer'
    }
