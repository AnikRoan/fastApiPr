"""empty message

Revision ID: 34ea86c1bc6a
Revises: 
Create Date: 2025-09-08 14:01:42.660534

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '34ea86c1bc6a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=True))
    pass

def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts','content')
    pass
