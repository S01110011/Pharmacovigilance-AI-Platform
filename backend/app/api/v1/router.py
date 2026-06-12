from fastapi import APIRouter

from app.schemas import (
    ClinicalNlpRequest,
    ClinicalNlpResponse,
    ExplainabilityRequest,
    ExplainabilityResponse,
    MolecularPredictionRequest,
    MolecularPredictionResponse,
    PolypharmacyRequest,
    PolypharmacyResponse,
    ScreeningRequest,
    ScreeningResponse,
    SignalRequest,
    SignalResponse,
)
from app.services.clinical_nlp import extract_clinical_entities
from app.services.discovery import virtual_screen
from app.services.explainability import explain_prediction
from app.services.knowledge_graph import get_neighborhood
from app.services.molecular import predict_molecular_properties
from app.services.pharmacovigilance import analyze_signal
from app.services.polypharmacy import score_polypharmacy
from app.services.regulatory import regulatory_readiness

api_router = APIRouter()


@api_router.post("/molecules/predict", response_model=MolecularPredictionResponse, tags=["molecular"])
def predict_molecule(request: MolecularPredictionRequest) -> MolecularPredictionResponse:
    return predict_molecular_properties(request)


@api_router.post("/discovery/screen", response_model=ScreeningResponse, tags=["drug-discovery"])
def screen_compounds(request: ScreeningRequest) -> ScreeningResponse:
    return virtual_screen(request)


@api_router.post("/explainability/attribution", response_model=ExplainabilityResponse, tags=["xai"])
def explain(request: ExplainabilityRequest) -> ExplainabilityResponse:
    return explain_prediction(request)


@api_router.get("/knowledge-graph/neighborhood/{entity_id}", tags=["knowledge-graph"])
def neighborhood(entity_id: str) -> dict[str, object]:
    return get_neighborhood(entity_id)


@api_router.post("/pharmacovigilance/signal", response_model=SignalResponse, tags=["pharmacovigilance"])
def signal(request: SignalRequest) -> SignalResponse:
    return analyze_signal(request)


@api_router.post("/polypharmacy/risk", response_model=PolypharmacyResponse, tags=["polypharmacy"])
def polypharmacy(request: PolypharmacyRequest) -> PolypharmacyResponse:
    return score_polypharmacy(request)


@api_router.post("/clinical-nlp/extract", response_model=ClinicalNlpResponse, tags=["clinical-nlp"])
def clinical_nlp(request: ClinicalNlpRequest) -> ClinicalNlpResponse:
    return extract_clinical_entities(request)


@api_router.get("/regulatory/readiness", tags=["regulatory"])
def readiness() -> dict[str, object]:
    return regulatory_readiness()

