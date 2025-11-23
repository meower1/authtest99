import pytest
from fastapi import status


def test_read_user_me(client, test_user):
    """Test reading current user information."""
    # Register and login
    client.post("/api/v1/auth/register", json=test_user)
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user["username"], "password": test_user["password"]},
    )
    token = login_response.json()["access_token"]

    # Get user info
    response = client.get(
        "/api/v1/users/me", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["email"] == test_user["email"]
    assert data["username"] == test_user["username"]


def test_read_user_me_unauthorized(client):
    """Test reading user info without authentication."""
    response = client.get("/api/v1/users/me")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_update_user_me(client, test_user):
    """Test updating current user information."""
    # Register and login
    client.post("/api/v1/auth/register", json=test_user)
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user["username"], "password": test_user["password"]},
    )
    token = login_response.json()["access_token"]

    # Update user info
    update_data = {"full_name": "Updated Name", "email": "updated@example.com"}
    response = client.put(
        "/api/v1/users/me",
        json=update_data,
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["full_name"] == update_data["full_name"]
    assert data["email"] == update_data["email"]


def test_update_user_password(client, test_user):
    """Test updating user password."""
    # Register and login
    client.post("/api/v1/auth/register", json=test_user)
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user["username"], "password": test_user["password"]},
    )
    token = login_response.json()["access_token"]

    # Update password
    new_password = "newpassword123"
    response = client.put(
        "/api/v1/users/me",
        json={"password": new_password},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == status.HTTP_200_OK

    # Try logging in with new password
    login_response = client.post(
        "/api/v1/auth/login",
        data={"username": test_user["username"], "password": new_password},
    )
    assert login_response.status_code == status.HTTP_200_OK
