from app.schemas import ScreeningHit, ScreeningRequest, ScreeningResponse
from app.services.molecular import predict_molecular_properties, tanimoto_like_similarity


def virtual_screen(request: ScreeningRequest) -> ScreeningResponse:
    hits: list[ScreeningHit] = []
    for candidate in request.candidates:
        similarity = tanimoto_like_similarity(request.query_smiles, candidate.smiles)
        prediction = predict_molecular_properties(candidate)
        repurposing_score = round(0.55 * similarity + 0.25 * prediction.qsar_activity_score + 0.20 * prediction.admet_score, 3)
        safety_penalty = 0.2 if prediction.toxicity_risk == "high" or prediction.herg_risk == "high" else 0.0
        hits.append(
            ScreeningHit(
                compound_id=candidate.compound_id,
                similarity=similarity,
                repurposing_score=repurposing_score,
                safety_adjusted_score=round(max(0.0, repurposing_score - safety_penalty), 3),
            )
        )
    return ScreeningResponse(hits=sorted(hits, key=lambda hit: hit.safety_adjusted_score, reverse=True))

