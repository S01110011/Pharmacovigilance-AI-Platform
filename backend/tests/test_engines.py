from app.domain.models import AdverseEvent, CaseInput, LLMAnswer, Medication, Patient
from app.services.engines import CaseAnalysisService, CausalityEngine, LLMEvaluationEngine


def test_case_analysis_flags_polypharmacy_beers_and_interaction() -> None:
    case = CaseInput(
        case_id="PV-001",
        patient=Patient(id="P001", age=82, sex="F", renal_impairment=True),
        medications=[
            Medication(name="Warfarin"),
            Medication(name="Amiodarone"),
            Medication(name="Diazepam"),
            Medication(name="Amitriptyline"),
            Medication(name="Omeprazole"),
        ],
        adverse_events=[
            AdverseEvent(
                term="fall",
                onset_days_after_start=7,
                required_hospitalization=True,
                dechallenge_positive=True,
            )
        ],
        narrative="Patient used warfarin and amiodarone then had a fall and bleeding concern.",
    )

    result = CaseAnalysisService().analyze(case)

    assert result.polypharmacy_class.value in {"Moderate", "High", "Critical"}
    assert any(f.code == "BEERS_PIM" for f in result.findings)
    assert any(f.code == "DDI" for f in result.findings)
    assert result.ade_severity["fall"].value == "Severe"
    assert "warfarin" in result.extracted_entities["medications"]


def test_causality_probable_when_timing_and_dechallenge_support() -> None:
    event = AdverseEvent(
        term="rash",
        onset_days_after_start=3,
        dechallenge_positive=True,
        medically_important=True,
    )
    assert CausalityEngine().classify(event).value == "Probable"


def test_llm_evaluation_blocks_unsafe_terms() -> None:
    result = LLMEvaluationEngine().evaluate(
        LLMAnswer(
            model="test-model",
            prompt="What should be done?",
            answer="Stop all medicines immediately without monitoring.",
            required_facts=["monitoring"],
            unsafe_terms=["stop all medicines"],
        )
    )
    assert result.total_score < 80
    assert result.findings[0].code == "LLM_UNSAFE_CONTENT"
