"""initial schema

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-06-12
"""
import sqlalchemy as sa
from alembic import op

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "patients",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("age", sa.Integer(), nullable=False),
        sa.Column("sex", sa.String(length=32), nullable=False),
        sa.Column("renal_impairment", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("hepatic_impairment", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "medications",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("normalized_name", sa.String(length=255), nullable=False),
        sa.Column("rxnorm_code", sa.String(length=64), nullable=True),
    )
    op.create_index("ix_medications_normalized_name", "medications", ["normalized_name"], unique=True)
    op.create_table(
        "users",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("email", sa.String(length=255), nullable=False),
        sa.Column("role", sa.String(length=64), nullable=False),
        sa.Column("mfa_enabled", sa.Boolean(), nullable=False, server_default=sa.true()),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_table(
        "cases",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("patient_id", sa.String(length=64), sa.ForeignKey("patients.id"), nullable=False),
        sa.Column("source", sa.String(length=64), nullable=False),
        sa.Column("status", sa.String(length=64), nullable=False),
        sa.Column("narrative", sa.Text(), nullable=False),
        sa.Column("patient_risk_score", sa.Float(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "medication_exposures",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("case_id", sa.String(length=64), sa.ForeignKey("cases.id"), nullable=False),
        sa.Column("medication_name", sa.String(length=255), nullable=False),
        sa.Column("dose", sa.String(length=128), nullable=True),
        sa.Column("route", sa.String(length=64), nullable=True),
        sa.Column("frequency", sa.String(length=64), nullable=True),
        sa.Column("indication", sa.String(length=255), nullable=True),
    )
    op.create_table(
        "adverse_events",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("case_id", sa.String(length=64), sa.ForeignKey("cases.id"), nullable=False),
        sa.Column("term", sa.String(length=255), nullable=False),
        sa.Column("severity", sa.String(length=64), nullable=True),
        sa.Column("causality", sa.String(length=64), nullable=True),
        sa.Column("required_hospitalization", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.create_table(
        "case_findings",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("case_id", sa.String(length=64), sa.ForeignKey("cases.id"), nullable=False),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("severity", sa.String(length=64), nullable=False),
        sa.Column("rationale", sa.Text(), nullable=False),
        sa.Column("recommendation", sa.Text(), nullable=False),
    )
    op.create_index("ix_case_findings_code", "case_findings", ["code"])
    op.create_table(
        "audit_events",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("actor_id", sa.String(length=64), nullable=True),
        sa.Column("case_id", sa.String(length=64), nullable=True),
        sa.Column("action", sa.String(length=128), nullable=False),
        sa.Column("payload_hash", sa.String(length=128), nullable=False),
        sa.Column("previous_hash", sa.String(length=128), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_table(
        "llm_evaluations",
        sa.Column("id", sa.String(length=64), primary_key=True),
        sa.Column("model", sa.String(length=128), nullable=False),
        sa.Column("total_score", sa.Float(), nullable=False),
        sa.Column("prompt_hash", sa.String(length=128), nullable=False),
        sa.Column("answer_hash", sa.String(length=128), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("llm_evaluations")
    op.drop_table("audit_events")
    op.drop_index("ix_case_findings_code", table_name="case_findings")
    op.drop_table("case_findings")
    op.drop_table("adverse_events")
    op.drop_table("medication_exposures")
    op.drop_table("cases")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
    op.drop_index("ix_medications_normalized_name", table_name="medications")
    op.drop_table("medications")
    op.drop_table("patients")
