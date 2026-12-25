"""REST endpoints for ProxyMate identity & preferences (/api/v1/agent)."""

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.user import User
from app.modules.agent_config.schemas import (
    AgentPreferenceRead,
    AgentPreferenceUpdate,
    AgentProfileRead,
    AgentProfileUpdate,
)
from app.modules.agent_config.service import (
    get_or_create_agent_preferences,
    get_or_create_agent_profile,
    update_agent_preferences,
    update_agent_profile,
)
from app.modules.identity.dependencies import get_current_user

router = APIRouter(prefix="/agent", tags=["Agent Configuration"])


def _client_ip(request: Request) -> str | None:
    return request.client.host if request.client else None


@router.get("/profile", response_model=AgentProfileRead)
async def read_agent_profile(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AgentProfileRead:
    """Fetch the authenticated owner's ProxyMate representation profile."""
    profile = await get_or_create_agent_profile(db, current_user)
    return AgentProfileRead.model_validate(profile)


@router.put("/profile", response_model=AgentProfileRead)
async def write_agent_profile(
    payload: AgentProfileUpdate,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AgentProfileRead:
    """Update the authenticated owner's ProxyMate representation profile."""
    profile = await update_agent_profile(
        db, current_user, payload, ip_address=_client_ip(request)
    )
    return AgentProfileRead.model_validate(profile)


@router.get("/preferences", response_model=AgentPreferenceRead)
async def read_agent_preferences(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AgentPreferenceRead:
    """Fetch behavioral and escalation preferences."""
    prefs = await get_or_create_agent_preferences(db, current_user)
    return AgentPreferenceRead.model_validate(prefs)


@router.put("/preferences", response_model=AgentPreferenceRead)
async def write_agent_preferences(
    payload: AgentPreferenceUpdate,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AgentPreferenceRead:
    """Update behavioral and escalation preferences."""
    prefs = await update_agent_preferences(
        db, current_user, payload, ip_address=_client_ip(request)
    )
    return AgentPreferenceRead.model_validate(prefs)
