"""
initial

Revision ID: 0001_initial
Revises: 
Create Date: 2026-01-17 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_initial'
down_revision = None
branch_labels = None
de_pends_on = None

def upgrade():
    op.create_table(
        'boardgame',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('min_players', sa.Integer(), nullable=True),
        sa.Column('max_players', sa.Integer(), nullable=True),
        sa.Column('play_time_minutes', sa.Integer(), nullable=True),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
    )


def downgrade():
    op.drop_table('boardgame')
