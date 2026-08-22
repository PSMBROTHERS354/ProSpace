"""seed default roles

Revision ID: dc41b2796fc5
Revises: d387735165f7
Create Date: 2026-07-10 19:46:12.045324

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'dc41b2796fc5'
down_revision: Union[str, None] = 'd387735165f7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None
def upgrade() -> None:
    op.execute("""
        INSERT INTO roles (id, name)
        VALUES
            (1, 'admin'),
            (2, 'moderator'),
            (3, 'user')
        ON CONFLICT (id) DO NOTHING;
    """)


def downgrade() -> None:
    op.execute("""
        DELETE FROM roles
        WHERE id IN (1, 2, 3);
    """)