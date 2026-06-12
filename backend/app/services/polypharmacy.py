from app.schemas import PolypharmacyRequest, PolypharmacyResponse

BEERS_MEDICATIONS = {"diphenhydramine", "amitriptyline", "diazepam", "glyburide"}
RENAL_ADJUST = {"metformin": 45.0, "gabapentin": 60.0, "enoxaparin": 30.0}
INTERACTIONS = {
    frozenset({"warfarin", "aspirin"}): "bleeding risk: warfarin + aspirin",
    frozenset({"clarithromycin", "simvastatin"}): "rhabdomyolysis risk: clarithromycin + simvastatin",
}


def score_polypharmacy(request: PolypharmacyRequest) -> PolypharmacyResponse:
    meds = {med.lower().strip() for med in request.medications}
    interaction_flags = [message for pair, message in INTERACTIONS.items() if pair <= meds]
    beers_flags = [f"Beers Criteria caution: {med}" for med in sorted(meds & BEERS_MEDICATIONS)]
    stopp_start_flags = []
    if request.patient_age >= 65 and len(meds) >= 5:
        stopp_start_flags.append("STOPP review recommended for polypharmacy in older adult")
    renal_flags = [
        f"renal dose review: {med} at eGFR {request.egfr:g}"
        for med, threshold in RENAL_ADJUST.items()
        if med in meds and request.egfr < threshold
    ]
    score = min(1.0, 0.08 * len(meds) + 0.2 * len(interaction_flags) + 0.15 * len(beers_flags) + 0.12 * len(renal_flags))
    return PolypharmacyResponse(
        interaction_flags=interaction_flags,
        beers_criteria_flags=beers_flags,
        stopp_start_flags=stopp_start_flags,
        renal_adjustment_flags=renal_flags,
        geriatric_risk_score=round(score, 3),
        risk_level="high" if score >= 0.66 else "moderate" if score >= 0.33 else "low",
    )

