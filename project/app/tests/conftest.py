import asyncio
import os
import pytest
from httpx import AsyncClient, ASGITransport
from dotenv import load_dotenv
from sqlalchemy import NullPool
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from main import app
from project.app.backend.db_depends import get_db
from project.app.backend.db import Base
from project.app.core.security import get_user
from project.app.api.schemas.schemas import ResponseUser

load_dotenv()

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
engine_test = create_async_engine(TEST_DATABASE_URL, poolclass=NullPool)
SessionTest = async_sessionmaker(engine_test, expire_on_commit=False, class_=AsyncSession)

@pytest.fixture
async def client():
    app.dependency_overrides[get_user] = lambda: ResponseUser(id=1, username='Test')

    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

    app.dependency_overrides.clear()

@pytest.fixture
def mock_fetch_ok(monkeypatch):
    async def fake_fetch_currency_data():
        return [
            {
                "code": 'USD',
                "name": 'dollar',
                "rate": '20',
                "country": 'US',
                "quantity": '1',
            },
            {
                "code": 'EUR',
                "name": 'euro',
                "rate": '25',
                "country": '-',
                "quantity": '1',
            },
        ]

    monkeypatch.setattr("project.app.api.endpoints.currency.fetch_currency_data", fake_fetch_currency_data)

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session", autouse=True)
async def prepare_database():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture()
async def db_session():
    async with SessionTest() as session:
        yield session

@pytest.fixture(autouse=True)
def override_get_db(db_session):
    async def _override():
        yield db_session
    app.dependency_overrides[get_db] = _override
    yield
    app.dependency_overrides.clear()
