"""update user role and profile fields

Revision ID: 4ed74bce5f8d
Revises: da9d82fe9fdd
Create Date: 2026-12-20 01:15:29.574196

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4ed74bce5f8d'
down_revision: Union[str, Sequence[str], None] = 'da9d82fe9fdd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    with op.batch_alter_table("users", recreate="always") as batch_op:
        batch_op.add_column(
            sa.Column(
                "role",
                sa.String(length=20),
                nullable=False,
                server_default=sa.text("'USER'")
            )
        )

        batch_op.create_check_constraint(
            "check_valid_user_role",
            "role IN ('ADMINISTRATOR', 'IT_SUPPORT', 'USER')"
        )


def downgrade():
    with op.batch_alter_table("users", recreate="always") as batch_op:
        batch_op.drop_constraint(
            "check_valid_user_role",
            type_="check"
        )
        batch_op.drop_column("role")
