"""baseline existing database

Revision ID: cf441fb5f955
Revises: 034cfaa04ae9
Create Date: 2026-11-30 12:44:29.026399

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cf441fb5f955'
down_revision: Union[str, Sequence[str], None] = '034cfaa04ae9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
