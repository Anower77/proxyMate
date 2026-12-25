"""Identity and authentication business logic."""

from uuid import UUID

import jwt
from fastapi import status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AppError
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.agent import AgentPreference, AgentProfile
from app.models.user import User
from app.modules.audit.service import record_audit_log
from app.modules.identity.schemas import (
    TokenPairResponse,
    UserLoginRequest,
    UserRegisterRequest,
    UserRead,
    UserUpdateRequest,
)


async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    """Lookup user case-insensitively by email."""
    stmt = select(User).where(User.email == email.lower().strip())
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def get_user_by_id(db: AsyncSession, user_id: UUID) -> User | None:
    """Lookup user by UUID."""
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def register_user(
    db: AsyncSession,
    payload: UserRegisterRequest,
    ip_address: str | None = None,
) -> TokenPairResponse:
    """Register a user and provision default ProxyMate agent identity & preferences."""
    normalized_email = payload.email.lower().strip()
    existing = await get_user_by_email(db, normalized_email)
    if existing is not None:
        raise AppError(
            message="An account with this email already exists.",
            code="EMAIL_ALREADY_REGISTERED",
            status_code=status.HTTP_409_CONFLICT,
        )

    user = User(
        email=normalized_email,
        full_name=payload.full_name.strip(),
        hashed_password=hash_password(payload.password),
        role="owner",
        is_active=True,
    )
    db.add(user)
    await db.flush()

    default_profile = AgentProfile(
        owner_id=user.id,
        agent_name="ProxyMate",
        represented_person_name=user.full_name,
        headline="Personal AI Meeting Representative",
        disclosure_statement=(
            f"Hello, I am ProxyMate, an AI meeting representative joining on behalf of {user.full_name}."
        ),
        is_default=True,
    )
    default_preferences = AgentPreference(owner_id=user.id)
    db.add_all([default_profile, default_preferences])

    await record_audit_log(
        db,
        user_id=user.id,
        action="identity.register",
        resource_type="user",
        resource_id=str(user.id),
        ip_address=ip_address,
        details={"email": user.email},
    )
    await db.commit()
    await db.refresh(user)

    return TokenPairResponse(
        access_token=create_access_token(user.id, user.email),
        refresh_token=create_refresh_token(user.id),
        user=UserRead.model_validate(user),
    )


async def authenticate_user(
    db: AsyncSession,
    payload: UserLoginRequest,
    ip_address: str | None = None,
) -> TokenPairResponse:
    """Verify user credentials and issue JWT access/refresh tokens."""
    normalized_email = payload.email.lower().strip()
    user = await get_user_by_email(db, normalized_email)
    if user is None or not verify_password(payload.password, user.hashed_password):
        await record_audit_log(
            db,
            user_id=user.id if user else None,
            action="identity.login_failed",
            resource_type="user",
            resource_id=str(user.id) if user else None,
            ip_address=ip_address,
            details={"email": normalized_email},
        )
        await db.commit()
        raise AppError(
            message="Invalid email or password.",
            code="INVALID_CREDENTIALS",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    if not user.is_active:
        raise AppError(
            message="This account is disabled.",
            code="ACCOUNT_DISABLED",
            status_code=status.HTTP_403_FORBIDDEN,
        )

    await record_audit_log(
        db,
        user_id=user.id,
        action="identity.login",
        resource_type="user",
        resource_id=str(user.id),
        ip_address=ip_address,
        details={"email": user.email},
    )
    await db.commit()

    return TokenPairResponse(
        access_token=create_access_token(user.id, user.email),
        refresh_token=create_refresh_token(user.id),
        user=UserRead.model_validate(user),
    )


async def refresh_user_tokens(db: AsyncSession, refresh_token: str) -> TokenPairResponse:
    """Validate a refresh token and issue a fresh token pair."""
    try:
        payload = decode_token(refresh_token, expected_type="refresh")
        user_id = UUID(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError) as exc:
        raise AppError(
            message="Invalid or expired refresh token.",
            code="INVALID_REFRESH_TOKEN",
            status_code=status.HTTP_401_UNAUTHORIZED,
        ) from exc

    user = await get_user_by_id(db, user_id)
    if user is None or not user.is_active:
        raise AppError(
            message="User account not found or inactive.",
            code="INVALID_REFRESH_TOKEN",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    return TokenPairResponse(
        access_token=create_access_token(user.id, user.email),
        refresh_token=create_refresh_token(user.id),
        user=UserRead.model_validate(user),
    )


async def update_user_profile(
    db: AsyncSession,
    user: User,
    payload: UserUpdateRequest,
    ip_address: str | None = None,
) -> User:
    """Update basic owner user metadata."""
    user.full_name = payload.full_name.strip()
    await record_audit_log(
        db,
        user_id=user.id,
        action="identity.profile_updated",
        resource_type="user",
        resource_id=str(user.id),
        ip_address=ip_address,
        details={"full_name": user.full_name},
    )
    await db.commit()
    await db.refresh(user)
    return user
