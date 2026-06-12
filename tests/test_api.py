import pytest
from fastapi.testclient import TestClient

from backend.app.core.config import Settings
from backend.app.main import create_app


client = TestClient(create_app())


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_prediction_endpoint() -> None:
    response = client.post(
        "/api/v1/molecules/predict",
        json={"compound_id": "CMPD-1", "smiles": "CC(=O)Oc1ccccc1C(=O)O"},
    )
    assert response.status_code == 200
    assert "admet_score" in response.json()


def test_clinical_nlp_endpoint() -> None:
    response = client.post(
        "/api/v1/clinical-nlp/extract",
        json={"note": "Patient on aspirin and warfarin reports bleeding and nausea."},
    )
    assert response.status_code == 200
    payload = response.json()
    assert "aspirin" in payload["medications"]
    assert "bleeding" in payload["adverse_events"]


def test_production_requires_strong_secret_key() -> None:
    with pytest.raises(ValueError):
        Settings(environment="production", secret_key="short")
