"""Agent profile and preference ORM models."""

from typing import TYPE_CHECKING, Any
from uuid import UUID

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, JSONBVariant, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.user import User


class AgentProfile(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Configurable identity profile for ProxyMate representing the owner."""

    __tablename__ = "agent_profiles"

    owner_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    agent_name: Mapped[str] = mapped_column(String(120), default="ProxyMate", nullable=False)
    represented_person_name: Mapped[str] = mapped_column(
        String(200), default="Anower Hossain", nullable=False
    )
    headline: Mapped[str] = mapped_column(String(300), default="", nullable=False)
    professional_background: Mapped[str] = mapped_column(Text, default="", nullable=False)
    work_experience: Mapped[list[dict[str, Any]]] = mapped_column(
        JSONBVariant, default=list, nullable=False
    )
    technical_skills: Mapped[list[str]] = mapped_column(
        JSONBVariant, default=list, nullable=False
    )
    projects_summary: Mapped[list[dict[str, Any]]] = mapped_column(
        JSONBVariant, default=list, nullable=False
    )
    architecture_knowledge: Mapped[str] = mapped_column(Text, default="", nullable=False)
    communication_style: Mapped[str] = mapped_column(
        String(255),
        default="Professional, natural, concise, technically accurate, and honest when information is missing.",
        nullable=False,
    )
    professional_opinions: Mapped[str] = mapped_column(Text, default="", nullable=False)
    disclosure_statement: Mapped[str] = mapped_column(
        Text,
        default="Hello, I am ProxyMate, an AI meeting representative joining on behalf of Anower Hossain.",
        nullable=False,
    )
    is_default: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    owner: Mapped["User"] = relationship(back_populates="agent_profiles")


class AgentPreference(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Behavioral and escalation preferences for the personal AI representative."""

    __tablename__ = "agent_preferences"

    owner_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )
    tone: Mapped[str] = mapped_column(String(100), default="professional", nullable=False)
    conciseness_level: Mapped[str] = mapped_column(
        String(50), default="concise", nullable=False
    )
    min_confidence_threshold: Mapped[float] = mapped_column(
        Float, default=0.72, nullable=False
    )
    silence_wait_ms: Mapped[int] = mapped_column(Integer, default=900, nullable=False)
    auto_disclose_identity: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )
    require_approval_for_commitments: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )
    custom_directives: Mapped[dict[str, Any]] = mapped_column(
        JSONBVariant, default=dict, nullable=False
    )

    owner: Mapped["User"] = relationship(back_populates="agent_preferences")
