from backend.app.schemas import MolecularPredictionRequest
from backend.app.services.molecular import predict_molecular_properties, tanimoto_like_similarity


def test_predict_molecular_properties_contains_admet_and_safety() -> None:
    response = predict_molecular_properties(
        MolecularPredictionRequest(compound_id="CMPD-ASPIRIN", smiles="CC(=O)Oc1ccccc1C(=O)O")
    )

    assert response.compound_id == "CMPD-ASPIRIN"
    assert 0 <= response.admet_score <= 1
    assert response.herg_risk in {"low", "moderate", "high"}
    assert response.cyp450_interaction


def test_similarity_is_exact_for_same_smiles() -> None:
    assert tanimoto_like_similarity("CCO", "CCO") == 1.0

