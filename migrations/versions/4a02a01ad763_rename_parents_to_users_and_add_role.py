"""rename_parents_to_users_and_add_role

Revision ID: 4a02a01ad763
Revises: 07cc51ee0a65
Create Date: 2026-07-01 12:24:52.715745

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4a02a01ad763'
down_revision: Union[str, Sequence[str], None] = '07cc51ee0a65'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


# def upgrade() -> None:
#     """Upgrade schema."""
#     op.rename_table("parents", "users")
#     role_enum = sa.Enum("USER", "ADMIN", name="role")
#     role_enum.create(op.get_bind(), checkfirst=True)
#     op.add_column("users", sa.Column("role", sa.Enum("USER", "ADMIN", name="role"), nullable=True))

# def downgrade() -> None:
#     """Downgrade schema."""

#     op.drop_column("users", "role")
#     role_enum = sa.Enum("USER", "ADMIN", name="role")
#     role_enum.drop(op.get_bind(), checkfirst=True)
#     op.rename_table("users", "parents")

def upgrade() -> None:
    """Upgrade schema."""
    # 1. Rename the table from "parents" to "users"
    op.rename_table('parents', 'users')

    # 2. Tell PostgreSQL to create our Role enum type
    # (Since PostgreSQL handles Enums as custom types, we must create it first)
    role_enum = sa.Enum('USER', 'ADMIN', name='role')
    role_enum.create(op.get_bind(), checkfirst=True)

    # 3. Add the 'role' column to the 'users' table
    # (You set nullable=True, which is perfect! It avoids errors with existing data)
    op.add_column('users', sa.Column('role', sa.Enum('USER', 'ADMIN', name='role'), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    # 1. Drop the 'role' column from the 'users' table first
    op.drop_column('users', 'role')

    # 2. Drop the custom Postgres Enum type
    role_enum = sa.Enum('USER', 'ADMIN', name='role')
    role_enum.drop(op.get_bind(), checkfirst=True)

    # 3. Rename the table back from "users" to "parents"
    op.rename_table('users', 'parents')
    