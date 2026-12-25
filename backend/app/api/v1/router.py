"""API v1 router aggregating domain modules and health checks."""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db, get_redis
from app.modules.agent_config.router import router as agent_router
from app.modules.audit.router import router as settings_router
from app.modules.identity.router import router as identity_router

api_v1_router = APIRouter()

api_v1_router.include_router(identity_router)
api_v1_router.include_router(agent_router)
api_v1_router.include_router(settings_router)


@api_v1_router.get("/health", tags=["Health"])
async def health_check(db: AsyncSession = Depends(get_db)) -> JSONResponse:
    """Verify API, PostgreSQL, and Redis connectivity."""
    db_status = "ok"
    redis_status = "ok"

    try:
        await db.execute(text("SELECT 1"))
    except Exception as exc:  # pragma: no cover - surfaced in health payload
        db_status = f"error: {type(exc).__name__}"

    try:
        redis = get_redis()
        await redis.ping()
    except Exception as exc:  # pragma: no cover - surfaced in health payload
        redis_status = f"error: {type(exc).__name__}"

    healthy = db_status == "ok" and redis_status == "ok"
    return JSONResponse(
        status_code=status.HTTP_200_OK if healthy else status.HTTP_503_SERVICE_UNAVAILABLE,
        content={
            "status": "healthy" if healthy else "degraded",
            "service": "proxymate-backend",
            "dependencies": {
                "postgres": db_status,
                "redis": redis_status,
            },
        },
    )
