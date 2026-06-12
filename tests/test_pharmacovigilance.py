from backend.app.schemas import SignalRequest
from backend.app.services.pharmacovigilance import analyze_signal


def test_signal_detection_returns_disproportionality_metrics() -> None:
    signal = analyze_signal(
        SignalRequest(drug="aspirin", adverse_event="bleeding", a=120, b=2400, c=800, d=50000)
    )

    assert signal.ror > 1
    assert signal.prr > 1
    assert signal.triage_level in {"monitor", "review", "urgent"}

