
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.models.migration import MigrationSession, IntakeProfile
from app.schemas.intake import (
    IntakeCreate,
    IntakeCreated,
    MigrationSessionRead,
)


router = APIRouter()


@router.post(
    "",
    response_model=IntakeCreated,
    status_code=status.HTTP_201_CREATED,
)
async def create_intake(
    payload: IntakeCreate,
    db: AsyncSession = Depends(get_db),
):
    session = MigrationSession(
        preferred_language=payload.preferred_language,
        target_emirate=payload.target_emirate,
        status="intake_completed",
    )

    profile = IntakeProfile(
        origin_country=payload.origin_country,
        migration_goal=payload.migration_goal,
        arrival_status=payload.arrival_status,
        household_type=payload.household_type,
        employment_status=payload.employment_status,
        budget_range=payload.budget_range,
        notes=payload.notes,
        target_city=payload.target_city,
        planned_move_date=payload.planned_move_date,
        timeline_urgency=payload.timeline_urgency,
        housing_type=payload.housing_type,
        documents_status=payload.documents_status,
        additional_preferences=payload.additional_preferences,
    )

    session.intake_profile = profile
    db.add(session)

    await db.commit()
    await db.refresh(session)

    return IntakeCreated(
        session_id=session.id,
        status=session.status,
        message="Your migration intake has been saved.",
    )


@router.get(
    "/sessions/{session_id}",
    response_model=MigrationSessionRead,
)
async def get_session(
    session_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(MigrationSession)
        .options(selectinload(MigrationSession.intake_profile))
        .where(MigrationSession.id == session_id)
    )

    session = result.scalar_one_or_none()

    if session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Migration session not found",
        )

    return session
