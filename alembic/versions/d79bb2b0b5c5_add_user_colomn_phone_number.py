"""add user colomn phone number

Revision ID: d79bb2b0b5c5
Revises: 34ea86c1bc6a
Create Date: 2025-09-08 14:32:29.479841

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd79bb2b0b5c5'
down_revision: Union[str, Sequence[str], None] = '34ea86c1bc6a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content_type', sa.String(), nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
