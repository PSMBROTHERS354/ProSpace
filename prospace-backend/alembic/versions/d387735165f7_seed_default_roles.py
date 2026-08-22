from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "d387735165f7"
down_revision: Union[str, None] = "7618bb74d56a"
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