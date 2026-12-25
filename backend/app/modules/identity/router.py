"""REST endpoints for identity and authentication (/api/v1/profile)."""

from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.user import User
from app.modules.identity.dependencies import get_current_user
from app.modules.identity.schemas import (
    RefreshTokenRequest,
    TokenPairResponse,
    UserLoginRequest,
    UserRead,
    UserRegisterRequest,
    UserUpdateRequest,
)
from app.modules.identity.service import (
    authenticate_user,
    refresh_user_tokens,
    register_user,
    update_user_profile,
)

router = APIRouter(prefix="/profile", tags=["Identity & Profile"])


def _client_ip(request: Request) -> str | None:
    return request.client.host if request.client else None


@router.post(
    "/register",
    response_model=TokenPairResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    payload: UserRegisterRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> TokenPairResponse:
    """Register an owner account and provision default ProxyMate identity."""
    return await register_user(db, payload, ip_address=_client_ip(request))


@router.post("/login", response_model=TokenPairResponse)
async def login(
    payload: UserLoginRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> TokenPairResponse:
    """Authenticate with email/password and return JWT access & refresh tokens."""
    return await authenticate_user(db, payload, ip_address=_client_ip(request))


@router.post("/refresh", response_model=TokenPairResponse)
async def refresh(
    payload: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
) -> TokenPairResponse:
    """Exchange a valid refresh token for a new token pair."""
    return await refresh_user_tokens(db, payload.refresh_token)


@router.get("/me", response_model=UserRead)
async def read_me(current_user: User = Depends(get_current_user)) -> UserRead:
    """Return the authenticated owner's profile."""
    return UserRead.model_validate(current_user)


@router.patch("/me", response_model=UserRead)
async def update_me(
    payload: UserUpdateRequest,
    request: Request,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserRead:
    """Update the authenticated owner's display name."""
    updated = await update_user_profile(
        db, current_user, payload, ip_address=_client_ip(request)
    )
    return UserRead.model_validate(updated)
