from backend.app.schemas import ExplainabilityRequest, MolecularPredictionRequest, ScreeningRequest
from backend.app.services.discovery import virtual_screen
from backend.app.services.explainability import explain_prediction
from backend.app.services.knowledge_graph import get_neighborhood
from backend.app.services.regulatory import regulatory_readiness


def test_virtual_screen_sorts_hits_by_safety_adjusted_score() -> None:
    response = virtual_screen(
        ScreeningRequest(
            query_smiles="CCO",
            candidates=[
                MolecularPredictionRequest(compound_id="A", smiles="CCO"),
                MolecularPredictionRequest(compound_id="B", smiles="CCCCCCCC"),
            ],
        )
    )

    assert response.hits[0].compound_id == "A"
    assert response.hits[0].safety_adjusted_score >= response.hits[-1].safety_adjusted_score


def test_explainability_returns_attribution_and_attention() -> None:
    response = explain_prediction(ExplainabilityRequest(smiles="CCO", prediction_task="toxicity"))

    assert response.task == "toxicity"
    assert response.feature_attribution
    assert response.attention_visualization
    assert response.shap_compatible.keys() == response.feature_attribution.keys()


def test_knowledge_graph_returns_known_neighbors() -> None:
    response = get_neighborhood("drug:aspirin")

    assert response["neighbors"]
    assert response["neighbors"][0]["target"].startswith("disease:")


def test_regulatory_readiness_lists_controls() -> None:
    response = regulatory_readiness()

    assert response["readiness_score"] == 1.0
    assert response["controls"]["rbac"] is True

