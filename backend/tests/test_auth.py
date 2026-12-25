"""Tests for identity registration, JWT authentication, refresh, and audit logging."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_login_refresh_and_me(client: AsyncClient) -> None:
    register_resp = await client.post(
        "/api/v1/profile/register",
        json={
            "email": "anower@proxymate.dev",
            "full_name": "Anower Hossain",
            "password": "StrongPassword123!",
        },
    )
    assert register_resp.status_code == 201, register_resp.text
    reg_data = register_resp.json()
    assert reg_data["token_type"] == "bearer"
    assert reg_data["user"]["email"] == "anower@proxymate.dev"
    assert reg_data["user"]["full_name"] == "Anower Hossain"

    # Duplicate email fails cleanly with 409
    dup_resp = await client.post(
        "/api/v1/profile/register",
        json={
            "email": "anower@proxymate.dev",
            "full_name": "Anower Hossain",
            "password": "StrongPassword123!",
        },
    )
    assert dup_resp.status_code == 409
    assert dup_resp.json()["error"]["code"] == "EMAIL_ALREADY_REGISTERED"

    # Access protected /me endpoint
    me_resp = await client.get(
        "/api/v1/profile/me",
        headers={"Authorization": f"Bearer {reg_data['access_token']}"},
    )
    assert me_resp.status_code == 200
    assert me_resp.json()["email"] == "anower@proxymate.dev"

    # Refresh token cannot be used as access token (token type separation)
    bad_access_resp = await client.get(
        "/api/v1/profile/me",
        headers={"Authorization": f"Bearer {reg_data['refresh_token']}"},
    )
    assert bad_access_resp.status_code == 401

    # Refresh token exchange succeeds
    refresh_resp = await client.post(
        "/api/v1/profile/refresh",
        json={"refresh_token": reg_data["refresh_token"]},
    )
    assert refresh_resp.status_code == 200
    assert refresh_resp.json()["access_token"]

    # Wrong password rejected
    bad_login = await client.post(
        "/api/v1/profile/login",
        json={"email": "anower@proxymate.dev", "password": "wrong-password"},
    )
    assert bad_login.status_code == 401

    # Valid login succeeds
    good_login = await client.post(
        "/api/v1/profile/login",
        json={"email": "anower@proxymate.dev", "password": "StrongPassword123!"},
    )
    assert good_login.status_code == 200
    login_token = good_login.json()["access_token"]

    # Audit logs recorded registration, failed login, and successful login
    audit_resp = await client.get(
        "/api/v1/settings/audit-logs",
        headers={"Authorization": f"Bearer {login_token}"},
    )
    assert audit_resp.status_code == 200
    actions = {entry["action"] for entry in audit_resp.json()}
    assert {"identity.register", "identity.login_failed", "identity.login"}.issubset(
        actions
    )
