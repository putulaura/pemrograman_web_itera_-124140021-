"""Membuat tabel kategori dan buku.

Revision ID: 0001
Revises:
"""
from alembic import op
import sqlalchemy as sa

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(length=100), nullable=False),
        sa.Column("deskripsi", sa.Text(), nullable=True),
        sa.UniqueConstraint("nama", name="uq_kategori_nama"),
    )
    op.create_table(
        "buku",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("judul", sa.String(length=150), nullable=False),
        sa.Column("penulis", sa.String(length=100), nullable=False),
        sa.Column("tahun_terbit", sa.Integer(), nullable=False),
        sa.Column("kategori_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["kategori_id"], ["kategori.id"], name="fk_buku_kategori_id_kategori"
        ),
    )

def downgrade():
    op.drop_table("buku")
    op.drop_table("kategori")
