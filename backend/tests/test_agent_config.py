"""Tests for ProxyMate agent configuration & integration readiness endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_agent_profile_and_preferences_lifecycle(client: AsyncClient) -> None:
    reg = await client.post(
        "/api/v1/profile/register",
        json={
            "email": "owner@proxymate.dev",
            "full_name": "Anower Hossain",
            "password": "StrongPassword123!",
        },
    )
    assert reg.status_code == 201
    headers = {"Authorization": f"Bearer {reg.json()['access_token']}"}

    # Unauthenticated request rejected
    unauth = await client.get("/api/v1/agent/profile")
    assert unauth.status_code == 401

    # Default ProxyMate profile provisioned on registration
    profile_resp = await client.get("/api/v1/agent/profile", headers=headers)
    assert profile_resp.status_code == 200
    profile = profile_resp.json()
    assert profile["agent_name"] == "ProxyMate"
    assert profile["represented_person_name"] == "Anower Hossain"
    assert "AI meeting representative" in profile["disclosure_statement"]

    # Update representation profile
    update_resp = await client.put(
        "/api/v1/agent/profile",
        headers=headers,
        json={
            "agent_name": "ProxyMate",
            "represented_person_name": "Anower Hossain",
            "headline": "Senior Backend & AI Systems Engineer",
            "professional_background": "Builds distributed Python and cloud-native platforms.",
            "work_experience": [{"role": "Lead Engineer", "focus": "Backend & AI"}],
            "technical_skills": ["Python", "FastAPI", "PostgreSQL", "AWS"],
            "projects_summary": [{"name": "ProxyMate", "status": "Active"}],
            "architecture_knowledge": "Modular monoliths, pgvector RAG, event-driven workers.",
            "communication_style": "Concise, technical, and transparent.",
            "professional_opinions": "Prefer clean modular boundaries before premature microservices.",
            "disclosure_statement": "Hello, I am ProxyMate, Anower Hossain's AI meeting representative.",
        },
    )
    assert update_resp.status_code == 200
    assert update_resp.json()["technical_skills"] == [
        "Python",
        "FastAPI",
        "PostgreSQL",
        "AWS",
    ]

    # Preferences defaults and update
    prefs_resp = await client.get("/api/v1/agent/preferences", headers=headers)
    assert prefs_resp.status_code == 200
    assert prefs_resp.json()["require_approval_for_commitments"] is True

    prefs_update = await client.put(
        "/api/v1/agent/preferences",
        headers=headers,
        json={
            "tone": "direct-technical",
            "conciseness_level": "concise",
            "min_confidence_threshold": 0.8,
            "silence_wait_ms": 750,
            "auto_disclose_identity": True,
            "require_approval_for_commitments": True,
            "custom_directives": {"never_negotiate_salary": True},
        },
    )
    assert prefs_update.status_code == 200
    assert prefs_update.json()["min_confidence_threshold"] == 0.8

    # Integrations readiness endpoint does not expose secrets
    int_resp = await client.get("/api/v1/settings/integrations", headers=headers)
    assert int_resp.status_code == 200
    providers = [item["provider"] for item in int_resp.json()]
    assert any("OpenAI" in p for p in providers)
    assert any("Recall.ai" in p for p in providers)
