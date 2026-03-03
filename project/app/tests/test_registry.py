import pytest

@pytest.mark.asyncio
async def test_registry_ok(client):
    payload = {"username": "alice", "password": "aga"}

    response = await client.post("/auth/register/", json=payload)
    assert response.status_code == 201

    data = response.json()
    assert data["transaction"] == "Successful"
    assert data["username"] == "alice"
    assert "id" in data
    assert "password" not in data

@pytest.mark.asyncio
async def test_registry_duplicate_username(client):
    payload = {"username": "bob", "password": "123"}

    response1 = await client.post("/auth/register/", json=payload)
    assert response1.status_code == 201

    response2 = await client.post("/auth/register/", json=payload)
    assert response2.status_code == 409

@pytest.mark.asyncio
async def test_registry_validation_error(client):
    payload = {"username": "", "password": "1"}

    response = await client.post("/auth/register/", json=payload)
    assert response.status_code == 422