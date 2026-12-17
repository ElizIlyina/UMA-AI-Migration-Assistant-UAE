"""Initial migration session and intake schema."""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "migration_sessions",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("status", sa.String(32), nullable=False, server_default="intake"),
        sa.Column("preferred_language", sa.String(8), nullable=False, server_default="en"),
        sa.Column("target_emirate", sa.String(64), nullable=False, server_default="Dubai"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_table(
        "intake_profiles",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("session_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("migration_sessions.id", ondelete="CASCADE"), nullable=False, unique=True),
        sa.Column("origin_country", sa.String(100), nullable=True),
        sa.Column("migration_goal", sa.String(80), nullable=False),
        sa.Column("arrival_status", sa.String(40), nullable=False),
        sa.Column("household_type", sa.String(40), nullable=True),
        sa.Column("employment_status", sa.String(60), nullable=True),
        sa.Column("budget_range", sa.String(60), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_intake_profiles_session_id", "intake_profiles", ["session_id"], unique=True)

def downgrade():
    op.drop_index("ix_intake_profiles_session_id", table_name="intake_profiles")
    op.drop_table("intake_profiles")
    op.drop_table("migration_sessions")
