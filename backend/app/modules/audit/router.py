"""REST endpoints for settings, integration readiness, and audit logs (/api/v1/settings)."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.db.session import get_db
from app.models.user import User
from app.modules.audit.schemas import AuditLogRead, IntegrationStatusRead
from app.modules.audit.service import list_user_audit_logs
from app.modules.identity.dependencies import get_current_user

router = APIRouter(prefix="/settings", tags=["Settings & Audit"])


@router.get("/audit-logs", response_model=list[AuditLogRead])
async def get_audit_logs(
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[AuditLogRead]:
    """List recent audit log entries for the authenticated owner."""
    logs = await list_user_audit_logs(db, current_user.id, limit=limit, offset=offset)
    return [AuditLogRead.model_validate(entry) for entry in logs]


@router.get("/integrations", response_model=list[IntegrationStatusRead])
async def get_integrations_status(
    _current_user: User = Depends(get_current_user),
) -> list[IntegrationStatusRead]:
    """Report configuration status of external integrations without exposing secrets."""
    settings = get_settings()
    return [
        IntegrationStatusRead(
            provider="OpenAI API & Realtime",
            configured=bool(settings.OPENAI_API_KEY),
            phase="Phase 3 / Phase 6",
            notes="Required for embeddings, RAG synthesis, STT/TTS, and Realtime voice.",
        ),
        IntegrationStatusRead(
            provider="Recall.ai (Google Meet Media Provider)",
            configured=bool(settings.RECALL_API_KEY),
            phase="Phase 4",
            notes=(
                "Initial candidate adapter implementing MeetingProvider. "
                "Google Meet Developer Preview Media API is deprecated on Jan 15, 2027 and excluded."
            ),
        ),
    ]
