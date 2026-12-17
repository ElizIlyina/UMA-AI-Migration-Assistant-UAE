
"""Extend intake profile with migration planning fields."""

from alembic import op
import sqlalchemy as sa


revision = "0002_extend_intake"
down_revision = "0001_initial_schema"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "intake_profiles",
        sa.Column("target_city", sa.String(100), nullable=True),
    )
    op.add_column(
        "intake_profiles",
        sa.Column("planned_move_date", sa.Date(), nullable=True),
    )
    op.add_column(
        "intake_profiles",
        sa.Column("timeline_urgency", sa.String(40), nullable=True),
    )
    op.add_column(
        "intake_profiles",
        sa.Column("housing_type", sa.String(50), nullable=True),
    )
    op.add_column(
        "intake_profiles",
        sa.Column("documents_status", sa.String(40), nullable=True),
    )
    op.add_column(
        "intake_profiles",
        sa.Column("additional_preferences", sa.Text(), nullable=True),
    )


def downgrade():
    op.drop_column("intake_profiles", "additional_preferences")
    op.drop_column("intake_profiles", "documents_status")
    op.drop_column("intake_profiles", "housing_type")
    op.drop_column("intake_profiles", "timeline_urgency")
    op.drop_column("intake_profiles", "planned_move_date")
    op.drop_column("intake_profiles", "target_city")
