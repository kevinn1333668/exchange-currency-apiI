import os
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer


from typing import Annotated
from passlib.context import CryptContext
from dotenv import load_dotenv
from datetime import datetime, timedelta
from jose import jwt, JWTError

from project.app.api.schemas.schemas import ResponseUser

load_dotenv()

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

async def create_access_token(user_id: int, username: str, expires_delta: timedelta):
    encode = {'sub': username, 'id': user_id}
    expires = datetime.now() + expires_delta
    encode.update({'exp': int(expires.timestamp())})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate user",
        )


def get_user_from_token(token: Annotated[str, Depends(oauth2_scheme)]) -> ResponseUser:
    try:
        payload = decode_token(token)
        username: str = payload['sub']
        user_id: int = payload['id']
        expire: int = payload['exp']

        if username is None or user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate user",
            )


        return ResponseUser(id=user_id, username=username)

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate user",
        )

def get_user(user: ResponseUser = Depends(get_user_from_token)) -> ResponseUser:
    return user




