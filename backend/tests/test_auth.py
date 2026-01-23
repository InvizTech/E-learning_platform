import pytest
from fastapi.testclient import TestClient


def test_register_success(client: TestClient):
    response = client.post(
        "/auth/register",
        json={
            "email": "testuser@example.com",
            "password": "strongpassword123",
            "name": "Test User",
            "gender": "prefer_not_to_say"
        }
    )
    assert response.status_code in (200, 201)
    assert "user_id" in response.json()


def test_login_invalid_credentials(client: TestClient):
    response = client.post(
        "/auth/login",
        data={"username": "nonexistent@example.com", "password": "wrong"}
    )
    assert response.status_code == 401