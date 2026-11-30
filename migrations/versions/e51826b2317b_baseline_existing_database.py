"""baseline existing database

Revision ID: e51826b2317b
Revises: 6244672e11bf
Create Date: 2026-11-30 12:50:11.592239

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e51826b2317b'
down_revision: Union[str, Sequence[str], None] = '6244672e11bf'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
