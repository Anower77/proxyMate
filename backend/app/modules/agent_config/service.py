"""Agent profile and preference management service."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.agent import AgentPreference, AgentProfile
from app.models.user import User
from app.modules.agent_config.schemas import AgentPreferenceUpdate, AgentProfileUpdate
from app.modules.audit.service import record_audit_log


async def get_or_create_agent_profile(db: AsyncSession, user: User) -> AgentProfile:
    """Return owner's default AgentProfile, provisioning one if missing."""
    stmt = select(AgentProfile).where(
        AgentProfile.owner_id == user.id,
        AgentProfile.is_default.is_(True),
    )
    result = await db.execute(stmt)
    profile = result.scalar_one_or_none()
    if profile is None:
        profile = AgentProfile(
            owner_id=user.id,
            agent_name="ProxyMate",
            represented_person_name=user.full_name,
            disclosure_statement=(
                f"Hello, I am ProxyMate, an AI meeting representative joining on behalf of {user.full_name}."
            ),
            is_default=True,
        )
        db.add(profile)
        await db.commit()
        await db.refresh(profile)
    return profile


async def update_agent_profile(
    db: AsyncSession,
    user: User,
    payload: AgentProfileUpdate,
    ip_address: str | None = None,
) -> AgentProfile:
    """Update owner's default AgentProfile and record an audit log entry."""
    profile = await get_or_create_agent_profile(db, user)
    for field, value in payload.model_dump().items():
        setattr(profile, field, value)

    await record_audit_log(
        db,
        user_id=user.id,
        action="agent_config.profile_updated",
        resource_type="agent_profile",
        resource_id=str(profile.id),
        ip_address=ip_address,
        details={"represented_person_name": profile.represented_person_name},
    )
    await db.commit()
    await db.refresh(profile)
    return profile


async def get_or_create_agent_preferences(
    db: AsyncSession, user: User
) -> AgentPreference:
    """Return owner's AgentPreference, provisioning defaults if missing."""
    stmt = select(AgentPreference).where(AgentPreference.owner_id == user.id)
    result = await db.execute(stmt)
    prefs = result.scalar_one_or_none()
    if prefs is None:
        prefs = AgentPreference(owner_id=user.id)
        db.add(prefs)
        await db.commit()
        await db.refresh(prefs)
    return prefs


async def update_agent_preferences(
    db: AsyncSession,
    user: User,
    payload: AgentPreferenceUpdate,
    ip_address: str | None = None,
) -> AgentPreference:
    """Update owner's AgentPreference and record an audit log entry."""
    prefs = await get_or_create_agent_preferences(db, user)
    for field, value in payload.model_dump().items():
        setattr(prefs, field, value)

    await record_audit_log(
        db,
        user_id=user.id,
        action="agent_config.preferences_updated",
        resource_type="agent_preference",
        resource_id=str(prefs.id),
        ip_address=ip_address,
        details={
            "tone": prefs.tone,
            "require_approval_for_commitments": prefs.require_approval_for_commitments,
        },
    )
    await db.commit()
    await db.refresh(prefs)
    return prefs
