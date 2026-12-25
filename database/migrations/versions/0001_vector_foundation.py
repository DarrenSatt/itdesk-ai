"""Prepare pgvector; no business or tenant tables yet."""
from alembic import op

revision = "0001_vector_foundation"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")


def downgrade():
    # The extension may predate this project or be shared. Do not drop it.
    pass
