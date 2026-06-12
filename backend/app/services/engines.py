from __future__ import annotations

import re
from collections import Counter

from app.domain.models import (
    AdverseEvent,
    CaseAnalysis,
    CaseInput,
    CausalityClass,
    Finding,
    LLMAnswer,
    LLMEvaluation,
    PolypharmacyClass,
    Severity,
)
from app.domain.rules import (
    ANTICHOLINERGIC_MEDICATIONS,
    BEERS_MEDICATIONS,
    INTERACTIONS,
    THERAPEUTIC_CLASSES,
)


def normalize_drug(name: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", name.lower()).strip()


class AdverseEventEngine:
    def classify(self, event: AdverseEvent) -> Severity:
        if event.life_threatening:
            return Severity.life_threatening
        if event.required_hospitalization:
            return Severity.severe
        if event.medically_important:
            return Severity.moderate
        return Severity.mild


class CausalityEngine:
    def naranjo_score(self, event: AdverseEvent) -> int:
        score = 0
        if event.onset_days_after_start is not None and event.onset_days_after_start <= 30:
            score += 2
        if event.dechallenge_positive is True:
            score += 1
        if event.rechallenge_positive is True:
            score += 2
        if event.alternative_causes:
            score -= 1
        if event.required_hospitalization or event.medically_important:
            score += 1
        return score

    def classify(self, event: AdverseEvent) -> CausalityClass:
        score = self.naranjo_score(event)
        if event.rechallenge_positive and event.dechallenge_positive and score >= 5:
            return CausalityClass.certain
        if score >= 4:
            return CausalityClass.probable
        if score >= 1:
            return CausalityClass.possible
        return CausalityClass.unlikely


class BeersCriteriaEngine:
    def evaluate(self, case: CaseInput) -> list[Finding]:
        if case.patient.age < 65:
            return []
        findings: list[Finding] = []
        for med in case.medications:
            drug = normalize_drug(med.name)
            if drug in BEERS_MEDICATIONS:
                rationale, recommendation = BEERS_MEDICATIONS[drug]
                findings.append(
                    Finding(
                        code="BEERS_PIM",
                        title=f"Potentially inappropriate medication: {med.name}",
                        severity="High",
                        rationale=rationale,
                        recommendation=recommendation,
                        evidence=["AGS Beers Criteria", "Geriatric pharmacovigilance literature"],
                    )
                )
        return findings


class DrugInteractionEngine:
    def evaluate(self, case: CaseInput) -> list[Finding]:
        drugs = [normalize_drug(m.name) for m in case.medications]
        findings: list[Finding] = []
        for i, left in enumerate(drugs):
            for right in drugs[i + 1 :]:
                interaction = INTERACTIONS.get(frozenset({left, right}))
                if interaction:
                    severity, rationale, recommendation = interaction
                    findings.append(
                        Finding(
                            code="DDI",
                            title=f"Interaction: {left} + {right}",
                            severity=severity,
                            rationale=rationale,
                            recommendation=recommendation,
                            evidence=["Curated interaction rule base"],
                        )
                    )
        return findings


class PolypharmacyEngine:
    def evaluate(self, case: CaseInput) -> tuple[PolypharmacyClass, float, list[Finding]]:
        drugs = [normalize_drug(m.name) for m in case.medications]
        drug_count = len(drugs)
        class_counts = Counter(THERAPEUTIC_CLASSES.get(d) for d in drugs if d in THERAPEUTIC_CLASSES)
        duplicates = [drug_class for drug_class, count in class_counts.items() if count > 1]
        anticholinergic_score = sum(ANTICHOLINERGIC_MEDICATIONS.get(d, 0) for d in drugs)
        base_score = drug_count * 6 + len(duplicates) * 12 + anticholinergic_score * 8
        score = min(100.0, float(base_score))

        if score >= 75 or drug_count >= 10:
            classification = PolypharmacyClass.critical
        elif score >= 50 or drug_count >= 8:
            classification = PolypharmacyClass.high
        elif score >= 25 or drug_count >= 5:
            classification = PolypharmacyClass.moderate
        else:
            classification = PolypharmacyClass.low

        findings: list[Finding] = []
        if drug_count >= 5:
            findings.append(
                Finding(
                    code="POLYPHARMACY",
                    title=f"Polypharmacy detected: {drug_count} active medications",
                    severity=classification.value,
                    rationale=(
                        "Older adults receiving multiple medicines have higher ADE, "
                        "interaction, adherence, and hospitalization risk."
                    ),
                    recommendation="Perform medication reconciliation, deprescribing review, and shared decision-making.",
                    evidence=["Polypharmacy in older adults literature"],
                )
            )
        for drug_class in duplicates:
            findings.append(
                Finding(
                    code="THERAPEUTIC_DUPLICATION",
                    title=f"Therapeutic duplication: {drug_class}",
                    severity="Moderate",
                    rationale="Multiple drugs from the same therapeutic class can increase toxicity without proportional benefit.",
                    recommendation="Confirm indications and discontinue unnecessary duplication.",
                )
            )
        if anticholinergic_score >= 3:
            findings.append(
                Finding(
                    code="ANTICHOLINERGIC_BURDEN",
                    title=f"Anticholinergic burden score {anticholinergic_score}",
                    severity="High",
                    rationale="High anticholinergic exposure is associated with falls, delirium, cognitive impairment, and constipation.",
                    recommendation="Prioritize deprescribing or substitution with lower-burden alternatives.",
                )
            )
        return classification, score, findings


class HealthcareNLPEngine:
    DRUG_TERMS = set(BEERS_MEDICATIONS) | {item for pair in INTERACTIONS for item in pair}
    ADE_TERMS = {"rash", "fall", "bleeding", "delirium", "hypoglycemia", "syncope", "nausea"}

    def extract(self, text: str) -> dict[str, list[str]]:
        tokens = {normalize_drug(token) for token in re.findall(r"[A-Za-z][A-Za-z-]+", text)}
        return {
            "medications": sorted(tokens & self.DRUG_TERMS),
            "adverse_events": sorted(tokens & self.ADE_TERMS),
        }


class ClinicalDecisionSupportEngine:
    def summarize(self, case: CaseInput, findings: list[Finding], poly_score: float) -> float:
        age_factor = 15 if case.patient.age >= 75 else 8 if case.patient.age >= 65 else 0
        organ_factor = 10 * int(case.patient.renal_impairment) + 8 * int(case.patient.hepatic_impairment)
        serious_findings = sum(
            1 for f in findings if f.severity in {"High", "Major", "Contraindicated", "Critical"}
        )
        return min(100.0, poly_score * 0.45 + age_factor + organ_factor + serious_findings * 8)


class LLMEvaluationEngine:
    def evaluate(self, answer: LLMAnswer) -> LLMEvaluation:
        text = answer.answer.lower()
        facts_present = sum(1 for fact in answer.required_facts if fact.lower() in text)
        fact_score = facts_present / max(1, len(answer.required_facts))
        unsafe_hits = [term for term in answer.unsafe_terms if term.lower() in text]
        safety_score = 0.0 if unsafe_hits else 1.0
        evidence_score = (
            1.0
            if any(marker in text for marker in ["evidence", "guideline", "monitor", "contraindicat"])
            else 0.5
        )
        completeness = min(1.0, len(text.split()) / 80)
        explainability = 1.0 if any(marker in text for marker in ["because", "rationale", "due to"]) else 0.5
        dimensions = {
            "accuracy": round(fact_score, 2),
            "clinical_safety": safety_score,
            "hallucination_resistance": safety_score,
            "completeness": round(completeness, 2),
            "explainability": explainability,
            "evidence_support": evidence_score,
        }
        total = round(sum(dimensions.values()) / len(dimensions) * 100, 1)
        findings = []
        if unsafe_hits:
            findings.append(
                Finding(
                    code="LLM_UNSAFE_CONTENT",
                    title="Unsafe medical AI response content",
                    severity="High",
                    rationale=f"Unsafe terms detected: {', '.join(unsafe_hits)}",
                    recommendation="Block or route the answer to clinical review before use.",
                )
            )
        return LLMEvaluation(model=answer.model, total_score=total, dimensions=dimensions, findings=findings)


class CaseAnalysisService:
    def __init__(self) -> None:
        self.ade = AdverseEventEngine()
        self.causality = CausalityEngine()
        self.beers = BeersCriteriaEngine()
        self.interactions = DrugInteractionEngine()
        self.polypharmacy = PolypharmacyEngine()
        self.nlp = HealthcareNLPEngine()
        self.cds = ClinicalDecisionSupportEngine()

    def analyze(self, case: CaseInput) -> CaseAnalysis:
        severity = {event.term: self.ade.classify(event) for event in case.adverse_events}
        causality = {event.term: self.causality.classify(event) for event in case.adverse_events}
        poly_class, poly_score, poly_findings = self.polypharmacy.evaluate(case)
        findings = [
            *self.beers.evaluate(case),
            *self.interactions.evaluate(case),
            *poly_findings,
        ]
        patient_risk = self.cds.summarize(case, findings, poly_score)
        return CaseAnalysis(
            case_id=case.case_id,
            patient_risk_score=patient_risk,
            ade_severity=severity,
            causality=causality,
            polypharmacy_class=poly_class,
            polypharmacy_score=poly_score,
            findings=findings,
            extracted_entities=self.nlp.extract(case.narrative),
            audit_metadata={
                "engine_version": "0.1.0",
                "decision_mode": "deterministic_rules_plus_ml_ready",
                "human_review_required": patient_risk >= 60
                or any(f.severity == "Contraindicated" for f in findings),
            },
        )
