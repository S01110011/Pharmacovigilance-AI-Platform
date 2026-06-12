from app.schemas import ExplainabilityRequest, ExplainabilityResponse
from app.services.molecular import molecular_descriptors


def explain_prediction(request: ExplainabilityRequest) -> ExplainabilityResponse:
    descriptors = molecular_descriptors(request.smiles)
    total = sum(abs(value) for value in descriptors.values()) or 1.0
    attributions = {name: round(value / total, 4) for name, value in descriptors.items()}
    attention = [
        {"token": token, "weight": round((index + 1) / max(1, len(request.smiles)), 3)}
        for index, token in enumerate(request.smiles[:24])
        if token.strip()
    ]
    uncertainty = round(0.12 + 0.01 * descriptors["halogens"], 3)
    return ExplainabilityResponse(
        task=request.prediction_task,
        feature_attribution=attributions,
        attention_visualization=attention,
        shap_compatible=attributions,
        lime_compatible={key: round(value * 0.92, 4) for key, value in attributions.items()},
        confidence=round(max(0.1, 1.0 - uncertainty), 3),
        uncertainty=uncertainty,
    )

