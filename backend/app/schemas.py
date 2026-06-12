from pydantic import BaseModel, Field


class MolecularPredictionRequest(BaseModel):
    compound_id: str = Field(examples=["CMPD-001"])
    smiles: str = Field(examples=["CC(=O)Oc1ccccc1C(=O)O"])


class MolecularPredictionResponse(BaseModel):
    compound_id: str
    qsar_activity_score: float
    admet_score: float
    toxicity_risk: str
    solubility_class: str
    oral_bioavailability: float
    herg_risk: str
    cyp450_interaction: list[str]
    confidence: float
    uncertainty: float
    descriptors: dict[str, float]


class ScreeningRequest(BaseModel):
    query_smiles: str
    candidates: list[MolecularPredictionRequest]


class ScreeningHit(BaseModel):
    compound_id: str
    similarity: float
    repurposing_score: float
    safety_adjusted_score: float


class ScreeningResponse(BaseModel):
    hits: list[ScreeningHit]


class ExplainabilityRequest(BaseModel):
    smiles: str
    prediction_task: str = "admet"


class ExplainabilityResponse(BaseModel):
    task: str
    feature_attribution: dict[str, float]
    attention_visualization: list[dict[str, float | str]]
    shap_compatible: dict[str, float]
    lime_compatible: dict[str, float]
    confidence: float
    uncertainty: float


class SignalRequest(BaseModel):
    drug: str
    adverse_event: str
    a: int = Field(ge=0)
    b: int = Field(ge=0)
    c: int = Field(ge=0)
    d: int = Field(ge=0)


class SignalResponse(BaseModel):
    drug: str
    adverse_event: str
    ror: float
    prr: float
    bayesian_signal_score: float
    who_umc_category: str
    triage_level: str


class PolypharmacyRequest(BaseModel):
    patient_age: int = Field(ge=0)
    egfr: float = Field(ge=0)
    medications: list[str]


class PolypharmacyResponse(BaseModel):
    interaction_flags: list[str]
    beers_criteria_flags: list[str]
    stopp_start_flags: list[str]
    renal_adjustment_flags: list[str]
    geriatric_risk_score: float
    risk_level: str


class ClinicalNlpRequest(BaseModel):
    note: str


class ClinicalNlpResponse(BaseModel):
    adverse_events: list[str]
    medications: list[str]
    icd_mappings: dict[str, str]
    snomed_mappings: dict[str, str]
    fhir_observation: dict[str, object]

