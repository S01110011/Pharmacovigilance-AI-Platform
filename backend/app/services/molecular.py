from __future__ import annotations

import math
from collections import Counter

from app.schemas import MolecularPredictionRequest, MolecularPredictionResponse


def molecular_descriptors(smiles: str) -> dict[str, float]:
    atoms = Counter(ch for ch in smiles if ch.isalpha())
    heavy_atoms = sum(atoms.values())
    hetero_atoms = atoms.get("N", 0) + atoms.get("O", 0) + atoms.get("S", 0) + atoms.get("P", 0)
    aromatic_tokens = smiles.count("c") + smiles.count("n")
    halogens = smiles.count("Cl") + smiles.count("Br") + atoms.get("F", 0) + atoms.get("I", 0)
    rings = sum(ch.isdigit() for ch in smiles)
    estimated_logp = max(-2.0, min(6.5, 0.18 * atoms.get("C", 0) + 0.45 * halogens - 0.35 * hetero_atoms))
    tpsa_proxy = 12.0 * hetero_atoms + 4.0 * aromatic_tokens
    return {
        "heavy_atoms": float(heavy_atoms),
        "hetero_atoms": float(hetero_atoms),
        "aromatic_tokens": float(aromatic_tokens),
        "halogens": float(halogens),
        "ring_closures": float(rings),
        "estimated_logp": round(estimated_logp, 3),
        "tpsa_proxy": round(tpsa_proxy, 3),
    }


def predict_molecular_properties(request: MolecularPredictionRequest) -> MolecularPredictionResponse:
    descriptors = molecular_descriptors(request.smiles)
    logp = descriptors["estimated_logp"]
    tpsa = descriptors["tpsa_proxy"]
    heavy_atoms = descriptors["heavy_atoms"]
    hetero_atoms = descriptors["hetero_atoms"]
    halogens = descriptors["halogens"]

    qsar = _bounded(0.45 + 0.04 * descriptors["aromatic_tokens"] + 0.03 * hetero_atoms - 0.015 * abs(logp - 2.5))
    admet = _bounded(0.82 - 0.035 * max(0.0, logp - 3.5) - 0.003 * max(0.0, tpsa - 90.0))
    oral_bioavailability = _bounded(0.9 - 0.006 * max(0.0, tpsa - 60.0) - 0.015 * max(0.0, heavy_atoms - 35.0))
    toxicity_score = _bounded(0.18 + 0.09 * halogens + 0.04 * max(0.0, logp - 4.0))
    herg_score = _bounded(0.12 + 0.08 * descriptors["aromatic_tokens"] + 0.08 * max(0.0, logp - 3.0))
    uncertainty = round(0.08 + 0.004 * min(40.0, heavy_atoms) + 0.03 * (1.0 - admet), 3)

    return MolecularPredictionResponse(
        compound_id=request.compound_id,
        qsar_activity_score=round(qsar, 3),
        admet_score=round(admet, 3),
        toxicity_risk=_risk_label(toxicity_score),
        solubility_class="low" if logp > 4.0 else "moderate" if logp > 2.0 else "high",
        oral_bioavailability=round(oral_bioavailability, 3),
        herg_risk=_risk_label(herg_score),
        cyp450_interaction=_cyp450_flags(logp, descriptors),
        confidence=round(max(0.1, 1.0 - uncertainty), 3),
        uncertainty=uncertainty,
        descriptors=descriptors,
    )


def tanimoto_like_similarity(left: str, right: str) -> float:
    left_tokens = set(_ngrams(left))
    right_tokens = set(_ngrams(right))
    if not left_tokens and not right_tokens:
        return 1.0
    return round(len(left_tokens & right_tokens) / len(left_tokens | right_tokens), 3)


def _ngrams(value: str, n: int = 2) -> list[str]:
    normalized = value.strip()
    if len(normalized) <= n:
        return [normalized]
    return [normalized[index : index + n] for index in range(len(normalized) - n + 1)]


def _cyp450_flags(logp: float, descriptors: dict[str, float]) -> list[str]:
    flags: list[str] = []
    if logp >= 3.0:
        flags.append("CYP3A4 substrate/inhibitor risk")
    if descriptors["aromatic_tokens"] >= 6:
        flags.append("CYP2D6 interaction risk")
    if descriptors["hetero_atoms"] >= 5:
        flags.append("CYP2C9 interaction risk")
    return flags or ["no major rule-based CYP450 alert"]


def _risk_label(score: float) -> str:
    if score >= 0.66:
        return "high"
    if score >= 0.33:
        return "moderate"
    return "low"


def _bounded(value: float) -> float:
    return 1.0 / (1.0 + math.exp(-4.0 * (value - 0.5)))

