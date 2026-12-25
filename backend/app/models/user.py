"""User ORM model for identity and ownership isolation."""

from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.agent import AgentPreference, AgentProfile
    from app.models.audit import AuditLog


class User(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Registered owner / user account."""

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(320), unique=True, index=True, nullable=False)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), default="owner", nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    agent_profiles: Mapped[list["AgentProfile"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
    )
    agent_preferences: Mapped[list["AgentPreference"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
    )
    audit_logs: Mapped[list["AuditLog"]] = relationship(back_populates="user")
