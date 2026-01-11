import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_tenant_flow(client: AsyncClient):
    # Create
    response = await client.post("/tenants/", json={
        "name": "Test Tenant",
        "slug": "test-tenant",
        "description": "Integration Test"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Tenant"
    tenant_id = data["id"]
    
    # Get
    response = await client.get(f"/tenants/{tenant_id}")
    assert response.status_code == 200
    assert response.json()["id"] == tenant_id

@pytest.mark.asyncio
async def test_auth_flow(client: AsyncClient):
    # Register
    email = "test@example.com"
    password = "password123"
    response = await client.post("/auth/register", json={
        "email": email,
        "password": password
    })
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == email
    
    # Login
    response = await client.post("/auth/login", json={
        "email": email,
        "password": password
    })
    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
