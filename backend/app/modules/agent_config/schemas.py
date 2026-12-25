"""Pydantic schemas for ProxyMate agent profile and preferences."""

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class AgentProfileRead(BaseModel):
    """Serialized ProxyMate identity profile."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    owner_id: UUID
    agent_name: str
    represented_person_name: str
    headline: str
    professional_background: str
    work_experience: list[dict[str, Any]]
    technical_skills: list[str]
    projects_summary: list[dict[str, Any]]
    architecture_knowledge: str
    communication_style: str
    professional_opinions: str
    disclosure_statement: str
    is_default: bool
    created_at: datetime
    updated_at: datetime


class AgentProfileUpdate(BaseModel):
    """Payload to update the agent representation profile."""

    agent_name: str = Field(default="ProxyMate", min_length=2, max_length=120)
    represented_person_name: str = Field(min_length=2, max_length=200)
    headline: str = Field(default="", max_length=300)
    professional_background: str = Field(default="")
    work_experience: list[dict[str, Any]] = Field(default_factory=list)
    technical_skills: list[str] = Field(default_factory=list)
    projects_summary: list[dict[str, Any]] = Field(default_factory=list)
    architecture_knowledge: str = Field(default="")
    communication_style: str = Field(min_length=5, max_length=255)
    professional_opinions: str = Field(default="")
    disclosure_statement: str = Field(min_length=10)


class AgentPreferenceRead(BaseModel):
    """Serialized agent behavioral preferences."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    owner_id: UUID
    tone: str
    conciseness_level: str
    min_confidence_threshold: float
    silence_wait_ms: int
    auto_disclose_identity: bool
    require_approval_for_commitments: bool
    custom_directives: dict[str, Any]
    created_at: datetime
    updated_at: datetime


class AgentPreferenceUpdate(BaseModel):
    """Payload to update agent behavioral and escalation preferences."""

    tone: str = Field(min_length=2, max_length=100)
    conciseness_level: str = Field(min_length=2, max_length=50)
    min_confidence_threshold: float = Field(ge=0.0, le=1.0)
    silence_wait_ms: int = Field(ge=200, le=5000)
    auto_disclose_identity: bool = True
    require_approval_for_commitments: bool = True
    custom_directives: dict[str, Any] = Field(default_factory=dict)
