"""Schemas for audit logs and system integration readiness."""

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class AuditLogRead(BaseModel):
    """Serialized audit log entry."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    user_id: UUID | None
    actor_type: str
    action: str
    resource_type: str
    resource_id: str | None
    ip_address: str | None
    details: dict[str, Any]
    created_at: datetime


class IntegrationStatusRead(BaseModel):
    """Read-only configuration readiness of external providers (never exposes secrets)."""

    provider: str
    configured: bool
    phase: str
    notes: str
