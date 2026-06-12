GRAPH = {
    "drug:aspirin": [
        {"target": "disease:cardiovascular", "relationship": "indication", "evidence": "approved"},
        {"target": "gene:PTGS1", "relationship": "inhibits", "evidence": "mechanistic"},
        {"target": "adverse_event:gastrointestinal_bleeding", "relationship": "associated_with", "evidence": "FAERS"},
    ],
    "gene:PTGS1": [
        {"target": "pathway:prostaglandin_synthesis", "relationship": "participates_in", "evidence": "curated"}
    ],
    "drug:metformin": [
        {"target": "disease:type_2_diabetes", "relationship": "indication", "evidence": "approved"},
        {"target": "protein:AMPK", "relationship": "activates", "evidence": "literature"},
    ],
}


def get_neighborhood(entity_id: str) -> dict[str, object]:
    return {"entity_id": entity_id, "neighbors": GRAPH.get(entity_id, [])}

