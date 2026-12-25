"""Pydantic schemas for user identity and JWT authentication."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegisterRequest(BaseModel):
    """User registration payload."""

    email: EmailStr
    full_name: str = Field(min_length=2, max_length=200)
    password: str = Field(min_length=8, max_length=128)


class UserLoginRequest(BaseModel):
    """Email/password login payload."""

    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class RefreshTokenRequest(BaseModel):
    """Refresh token exchange payload."""

    refresh_token: str = Field(min_length=10)


class UserUpdateRequest(BaseModel):
    """Update authenticated user's profile fields."""

    full_name: str = Field(min_length=2, max_length=200)


class UserRead(BaseModel):
    """Public representation of an authenticated user."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    email: EmailStr
    full_name: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class TokenPairResponse(BaseModel):
    """JWT access + refresh token pair returned on login/registration."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserRead
