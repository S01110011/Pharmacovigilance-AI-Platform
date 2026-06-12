from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class PatientRecord(Base):
    __tablename__ = "patients"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    age: Mapped[int] = mapped_column(Integer)
    sex: Mapped[str] = mapped_column(String(32))
    renal_impairment: Mapped[bool] = mapped_column(Boolean, default=False)
    hepatic_impairment: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    cases: Mapped[list["CaseRecord"]] = relationship(back_populates="patient")


class CaseRecord(Base):
    __tablename__ = "cases"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    patient_id: Mapped[str] = mapped_column(ForeignKey("patients.id"))
    source: Mapped[str] = mapped_column(String(64), default="api")
    status: Mapped[str] = mapped_column(String(64), default="new")
    narrative: Mapped[str] = mapped_column(Text, default="")
    patient_risk_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    patient: Mapped[PatientRecord] = relationship(back_populates="cases")
    medications: Mapped[list["MedicationExposureRecord"]] = relationship(back_populates="case")
    events: Mapped[list["AdverseEventRecord"]] = relationship(back_populates="case")
    findings: Mapped[list["FindingRecord"]] = relationship(back_populates="case")


class MedicationRecord(Base):
    __tablename__ = "medications"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    normalized_name: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    rxnorm_code: Mapped[str | None] = mapped_column(String(64), nullable=True)


class MedicationExposureRecord(Base):
    __tablename__ = "medication_exposures"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id"))
    medication_name: Mapped[str] = mapped_column(String(255))
    dose: Mapped[str | None] = mapped_column(String(128), nullable=True)
    route: Mapped[str | None] = mapped_column(String(64), nullable=True)
    frequency: Mapped[str | None] = mapped_column(String(64), nullable=True)
    indication: Mapped[str | None] = mapped_column(String(255), nullable=True)

    case: Mapped[CaseRecord] = relationship(back_populates="medications")


class AdverseEventRecord(Base):
    __tablename__ = "adverse_events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id"))
    term: Mapped[str] = mapped_column(String(255))
    severity: Mapped[str | None] = mapped_column(String(64), nullable=True)
    causality: Mapped[str | None] = mapped_column(String(64), nullable=True)
    required_hospitalization: Mapped[bool] = mapped_column(Boolean, default=False)

    case: Mapped[CaseRecord] = relationship(back_populates="events")


class FindingRecord(Base):
    __tablename__ = "case_findings"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id"))
    code: Mapped[str] = mapped_column(String(64), index=True)
    title: Mapped[str] = mapped_column(String(255))
    severity: Mapped[str] = mapped_column(String(64))
    rationale: Mapped[str] = mapped_column(Text)
    recommendation: Mapped[str] = mapped_column(Text)

    case: Mapped[CaseRecord] = relationship(back_populates="findings")


class UserRecord(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    role: Mapped[str] = mapped_column(String(64))
    mfa_enabled: Mapped[bool] = mapped_column(Boolean, default=True)


class AuditEventRecord(Base):
    __tablename__ = "audit_events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    actor_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    case_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    action: Mapped[str] = mapped_column(String(128))
    payload_hash: Mapped[str] = mapped_column(String(128))
    previous_hash: Mapped[str | None] = mapped_column(String(128), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class LLMEvaluationRecord(Base):
    __tablename__ = "llm_evaluations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: str(uuid4()))
    model: Mapped[str] = mapped_column(String(128))
    total_score: Mapped[float] = mapped_column(Float)
    prompt_hash: Mapped[str] = mapped_column(String(128))
    answer_hash: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

