
import uuid
from datetime import date, datetime

from sqlalchemy import (
    Date,
    DateTime,
    ForeignKey,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class MigrationSession(Base):
    __tablename__ = "migration_sessions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    status: Mapped[str] = mapped_column(
        String(32), default="intake", nullable=False
    )
    preferred_language: Mapped[str] = mapped_column(
        String(8), default="en", nullable=False
    )
    target_emirate: Mapped[str] = mapped_column(
        String(64), default="Dubai", nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    intake_profile: Mapped["IntakeProfile | None"] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
        uselist=False,
    )


class IntakeProfile(Base):
    __tablename__ = "intake_profiles"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    session_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("migration_sessions.id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    origin_country: Mapped[str | None] = mapped_column(String(100))
    migration_goal: Mapped[str] = mapped_column(String(80), nullable=False)
    arrival_status: Mapped[str] = mapped_column(String(40), nullable=False)

    household_type: Mapped[str | None] = mapped_column(String(40))
    employment_status: Mapped[str | None] = mapped_column(String(60))
    budget_range: Mapped[str | None] = mapped_column(String(60))
    notes: Mapped[str | None] = mapped_column(Text)

    # Intake v2 fields
    target_city: Mapped[str | None] = mapped_column(String(100))
    planned_move_date: Mapped[date | None] = mapped_column(Date)
    timeline_urgency: Mapped[str | None] = mapped_column(String(40))
    housing_type: Mapped[str | None] = mapped_column(String(50))
    documents_status: Mapped[str | None] = mapped_column(String(40))
    additional_preferences: Mapped[str | None] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    session: Mapped[MigrationSession] = relationship(
        back_populates="intake_profile"
    )
