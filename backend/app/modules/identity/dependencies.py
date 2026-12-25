"""FastAPI authentication dependencies."""

from uuid import UUID

import jwt
from fastapi import Depends, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AppError
from app.core.security import decode_token
from app.db.session import get_db
from app.models.user import User
from app.modules.identity.service import get_user_by_id

_bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer_scheme),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Resolve and validate the currently authenticated owner from a Bearer JWT."""
    if credentials is None or not credentials.credentials:
        raise AppError(
            message="Authentication credentials were not provided.",
            code="AUTHENTICATION_REQUIRED",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    try:
        payload = decode_token(credentials.credentials, expected_type="access")
        user_id = UUID(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError) as exc:
        raise AppError(
            message="Invalid or expired access token.",
            code="INVALID_ACCESS_TOKEN",
            status_code=status.HTTP_401_UNAUTHORIZED,
        ) from exc

    user = await get_user_by_id(db, user_id)
    if user is None or not user.is_active:
        raise AppError(
            message="Authenticated user no longer exists or is inactive.",
            code="USER_INACTIVE",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    return user
