import pytest
from sqlmodel.ext.asyncio.session import AsyncSession

from app.crud import user as crud_user
from app.models.user import User

@pytest.mark.asyncio
async def test_create_user(session: AsyncSession):
    user_in = User(name="Test User", email="test@example.com", password="password")
    user = await crud_user.create_user(session, user_in)
    assert user.name == "Test User"
    assert user.email == "test@example.com"
    assert user.id is not None

@pytest.mark.asyncio
async def test_get_user(session: AsyncSession):
    user_in = User(name="Get User", email="get@example.com", password="password")
    created_user = await crud_user.create_user(session, user_in)

    user = await crud_user.get_user(session, created_user.id)
    assert user is not None
    assert user.id == created_user.id
    assert user.email == created_user.email

@pytest.mark.asyncio
async def test_get_user_not_found(session: AsyncSession):
    user = await crud_user.get_user(session, 0)
    assert user is None

@pytest.mark.asyncio
async def test_get_users(session: AsyncSession):
    user1 = User(name="User 1", email="u1@example.com", password="pw")
    user2 = User(name="User 2", email="u2@example.com", password="pw")
    await crud_user.create_user(session, user1)
    await crud_user.create_user(session, user2)

    users = await crud_user.get_users(session)
    assert len(users) == 2
    assert users[0].email == "u1@example.com"
    assert users[1].email == "u2@example.com"

@pytest.mark.asyncio
async def test_update_user(session: AsyncSession):
    user_in = User(name="Update User", email="update@example.com", password="password")
    created_user = await crud_user.create_user(session, user_in)

    update_data = {"name": "Updated Name"}
    updated_user = await crud_user.update_user(session, created_user.id, update_data)

    assert updated_user is not None
    assert updated_user.name == "Updated Name"
    assert updated_user.email == "update@example.com"

@pytest.mark.asyncio
async def test_update_user_not_found(session: AsyncSession):
    updated_user = await crud_user.update_user(session, 0, {"name": "New"})
    assert updated_user is None

@pytest.mark.asyncio
async def test_delete_user(session: AsyncSession):
    user_in = User(name="Delete User", email="delete@example.com", password="password")
    created_user = await crud_user.create_user(session, user_in)

    result = await crud_user.delete_user(session, created_user.id)
    assert result is True

    deleted_user = await crud_user.get_user(session, created_user.id)
    assert deleted_user is None

@pytest.mark.asyncio
async def test_delete_user_not_found(session: AsyncSession):
    result = await crud_user.delete_user(session, 0)
    assert result is False
