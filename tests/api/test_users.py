import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_user(client: AsyncClient):
    response = await client.post(
        "/users",
        json={"name": "Test User", "email": "test@example.com", "password": "password"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test User"
    assert data["email"] == "test@example.com"
    assert "id" in data

@pytest.mark.asyncio
async def test_read_users(client: AsyncClient):
    # ユーザーを作成
    await client.post(
        "/users",
        json={"name": "User 1", "email": "user1@example.com", "password": "password"},
    )

    response = await client.get("/users")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1

@pytest.mark.asyncio
async def test_update_user(client: AsyncClient):
    # ユーザーを作成
    create_res = await client.post(
        "/users",
        json={"name": "Old Name", "email": "old@example.com", "password": "password"},
    )
    user_id = create_res.json()["id"]

    # 更新を実行
    response = await client.put(
        f"/users/{user_id}",
        json={"name": "New Name"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New Name"
    assert data["email"] == "old@example.com"

@pytest.mark.asyncio
async def test_update_user_not_found(client: AsyncClient):
    response = await client.put(
        "/users/0",
        json={"name": "New Name"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

@pytest.mark.asyncio
async def test_delete_user(client: AsyncClient):
    # ユーザーを作成
    create_res = await client.post(
        "/users",
        json={"name": "Delete Me", "email": "delete@example.com", "password": "password"},
    )
    user_id = create_res.json()["id"]

    # 削除を実行
    response = await client.delete(f"/users/{user_id}")
    assert response.status_code == 204

@pytest.mark.asyncio
async def test_delete_user_not_found(client: AsyncClient):
    response = await client.delete("/users/0")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"
