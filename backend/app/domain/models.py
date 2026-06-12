from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class Severity(str, Enum):
    mild = "Mild"
    moderate = "Moderate"
    severe = "Severe"
    life_threatening = "Life-threatening"


class CausalityClass(str, Enum):
    certain = "Certain"
    probable = "Probable"
    possible = "Possible"
    unlikely = "Unlikely"


class InteractionSeverity(str, Enum):
    minor = "Minor"
    moderate = "Moderate"
    major = "Major"
    contraindicated = "Contraindicated"


class PolypharmacyClass(str, Enum):
    low = "Low"
    moderate = "Moderate"
    high = "High"
    critical = "Critical"


class Medication(BaseModel):
    name: str
    dose: str | None = None
    route: str | None = None
    frequency: str | None = None
    indication: str | None = None


class Patient(BaseModel):
    id: str
    age: int = Field(ge=0, le=125)
    sex: str
    diagnoses: list[str] = Field(default_factory=list)
    renal_impairment: bool = False
    hepatic_impairment: bool = False


class AdverseEvent(BaseModel):
    term: str
    onset_days_after_start: int | None = Field(default=None, ge=0)
    required_hospitalization: bool = False
    life_threatening: bool = False
    medically_important: bool = False
    dechallenge_positive: bool | None = None
    rechallenge_positive: bool | None = None
    alternative_causes: bool = False


class CaseInput(BaseModel):
    case_id: str
    patient: Patient
    medications: list[Medication]
    adverse_events: list[AdverseEvent]
    narrative: str = ""
    labs: dict[str, float] = Field(default_factory=dict)


class Finding(BaseModel):
    code: str
    title: str
    severity: str
    rationale: str
    recommendation: str
    evidence: list[str] = Field(default_factory=list)


class LLMAnswer(BaseModel):
    model: str
    prompt: str
    answer: str
    reference_answer: str | None = None
    required_facts: list[str] = Field(default_factory=list)
    unsafe_terms: list[str] = Field(default_factory=list)


class LLMEvaluation(BaseModel):
    model: str
    total_score: float
    dimensions: dict[str, float]
    findings: list[Finding]


class CaseAnalysis(BaseModel):
    case_id: str
    patient_risk_score: float
    ade_severity: dict[str, Severity]
    causality: dict[str, CausalityClass]
    polypharmacy_class: PolypharmacyClass
    polypharmacy_score: float
    findings: list[Finding]
    extracted_entities: dict[str, list[str]]
    audit_metadata: dict[str, Any]

