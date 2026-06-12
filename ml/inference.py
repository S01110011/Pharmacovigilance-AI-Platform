from dataclasses import dataclass

from backend.app.schemas import MolecularPredictionRequest
from backend.app.services.molecular import predict_molecular_properties


@dataclass(frozen=True)
class InferenceResult:
    model_name: str
    prediction: float
    confidence: float
    uncertainty: float


class MolecularInferenceAdapter:
    """Adapter shape for future PyTorch, TensorFlow, DeepChem, XGBoost, and LightGBM models."""

    def __init__(self, model_name: str = "deterministic-admet-reference") -> None:
        self.model_name = model_name

    def predict_admet(self, compound_id: str, smiles: str) -> InferenceResult:
        response = predict_molecular_properties(
            MolecularPredictionRequest(compound_id=compound_id, smiles=smiles)
        )
        return InferenceResult(
            model_name=self.model_name,
            prediction=response.admet_score,
            confidence=response.confidence,
            uncertainty=response.uncertainty,
        )

