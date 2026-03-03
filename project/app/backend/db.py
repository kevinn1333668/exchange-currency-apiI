from sqlalchemy.ext.asyncio import create_async_engine, async_session, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from project.app.core.config import settings

engine = create_async_engine(settings.db_url, echo=False)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

class Base(DeclarativeBase):
    pass