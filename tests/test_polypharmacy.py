from backend.app.schemas import PolypharmacyRequest
from backend.app.services.polypharmacy import score_polypharmacy


def test_polypharmacy_flags_interaction_and_renal_risk() -> None:
    result = score_polypharmacy(
        PolypharmacyRequest(
            patient_age=78,
            egfr=40,
            medications=["warfarin", "aspirin", "metformin", "gabapentin", "diazepam"],
        )
    )

    assert result.interaction_flags
    assert result.beers_criteria_flags
    assert result.renal_adjustment_flags
    assert result.risk_level in {"moderate", "high"}

