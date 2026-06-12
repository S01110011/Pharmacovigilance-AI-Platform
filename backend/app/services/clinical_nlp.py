import re

from app.schemas import ClinicalNlpRequest, ClinicalNlpResponse

MEDICATION_LEXICON = {"aspirin", "warfarin", "metformin", "gabapentin", "simvastatin", "clarithromycin"}
ADVERSE_EVENT_LEXICON = {
    "rash": ("L27.0", "271807003"),
    "bleeding": ("R58", "131148009"),
    "nausea": ("R11.0", "422587007"),
    "dizziness": ("R42", "404640003"),
}


def extract_clinical_entities(request: ClinicalNlpRequest) -> ClinicalNlpResponse:
    tokens = {token.lower() for token in re.findall(r"[A-Za-z][A-Za-z0-9_-]+", request.note)}
    medications = sorted(tokens & MEDICATION_LEXICON)
    events = sorted(event for event in ADVERSE_EVENT_LEXICON if event in request.note.lower())
    icd = {event: ADVERSE_EVENT_LEXICON[event][0] for event in events}
    snomed = {event: ADVERSE_EVENT_LEXICON[event][1] for event in events}
    return ClinicalNlpResponse(
        adverse_events=events,
        medications=medications,
        icd_mappings=icd,
        snomed_mappings=snomed,
        fhir_observation={
            "resourceType": "Observation",
            "status": "preliminary",
            "code": {"text": "Adverse event extraction"},
            "valueString": ", ".join(events) if events else "none detected",
        },
    )

