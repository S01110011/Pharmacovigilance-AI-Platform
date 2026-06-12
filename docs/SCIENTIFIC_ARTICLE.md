# Pharmacovigilance AI Platform: A Regulated AI Architecture For Geriatric Polypharmacy Safety

## Abstract

Older adults are disproportionately exposed to adverse drug events because of multimorbidity, altered pharmacokinetics, fragmented care, and polypharmacy. This project presents a production-oriented pharmacovigilance platform that extends the theme of pharmacovigilance in older adults and polypharmacy into an integrated artificial intelligence system. The platform combines deterministic clinical rules, causality scoring, Beers criteria screening, interaction detection, healthcare NLP, executive dashboards, and medical LLM evaluation.

## Background

Polypharmacy in older adults is associated with drug-drug interactions, therapeutic duplication, anticholinergic burden, falls, delirium, hospitalization, and avoidable morbidity. Traditional pharmacovigilance workflows often separate case intake, medication review, causal assessment, and reporting. Modern healthcare AI systems can support these workflows, but only when explainability, auditability, validation, and human oversight are built into the architecture.

## Methods

The platform was designed using Clean Architecture, DDD, event-driven integration, API-first contracts, and regulatory software lifecycle principles. The first implementation uses transparent rules for adverse event severity, Naranjo-style causality, Beers medication alerts, polypharmacy classification, curated interaction pairs, and LLM rubric scoring. The system provides synthetic cases for repeatable testing.

## Results

The reference implementation exposes executable APIs for case analysis and LLM response evaluation. A sample geriatric case containing warfarin, amiodarone, diazepam, amitriptyline, and omeprazole produces interaction findings, Beers criteria alerts, anticholinergic burden, polypharmacy classification, ADE severity, causality class, and a patient risk score.

## Discussion

The key design choice is to make deterministic engines the auditable baseline and treat ML as a governed extension. This reduces clinical safety risk while preserving a path to XGBoost, LightGBM, Random Forest, SHAP explanations, BioBERT, ClinicalBERT, and MedAlpaca-based extraction.

## Conclusion

The platform demonstrates how geriatric pharmacovigilance research can evolve into a scalable AI-enabled product for hospitals, clinics, regulators, and healthcare AI evaluation teams.

