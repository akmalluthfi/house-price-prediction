"""create houses table

Revision ID: 0804aa40b6bb
Revises: bfa3fff259bb
Create Date: 2025-11-17 17:05:49.466132

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "0804aa40b6bb"
down_revision: Union[str, Sequence[str], None] = "bfa3fff259bb"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "houses",
        sa.Column("id", sa.Float, primary_key=True),
        sa.Column("price", sa.Integer, nullable=False),
        sa.Column("bedroom", sa.Integer, nullable=False),
        sa.Column("bathroom", sa.Integer, nullable=False),
        sa.Column("land_area", sa.Integer, nullable=False),
        sa.Column("building_area", sa.Integer, nullable=False),
        sa.Column(
            "location_id", sa.Integer, sa.ForeignKey("locations.id"), nullable=False
        ),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("houses")
