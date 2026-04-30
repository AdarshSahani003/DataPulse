"""Pytest configuration."""

import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.core.database import Base, get_db
from app.main import app
from app.models import Role


@pytest.fixture
async def test_db():
    """Create test database."""
    test_engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        echo=False,
    )

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    TestSessionLocal = sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    async def override_get_db():
        async with TestSessionLocal() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    yield TestSessionLocal

    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
async def client(test_db):
    """Create test client."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
async def test_user(test_db):
    """Create test user."""
    from app.auth.security import hash_password

    TestSessionLocal = test_db
    async with TestSessionLocal() as session:
        # Create role
        role = Role(
            name="viewer",
            description="Test role",
            permissions=["read_dataset"],
        )
        session.add(role)
        await session.flush()

        # Create user
        from app.models import User

        user = User(
            email="test@example.com",
            username="testuser",
            password_hash=hash_password("password123"),
            first_name="Test",
            last_name="User",
            role_id=role.id,
            is_active=True,
            is_verified=True,
        )
        session.add(user)
        await session.commit()

        return user


@pytest.mark.asyncio
async def test_health_check(client):
    """Test health check endpoint."""
    response = await client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
