# MLOps Plan

## Lifecycle

1. Register candidate datasets with provenance, deidentification evidence, and inclusion criteria.
2. Train baseline models for ADE detection using Random Forest, XGBoost, and LightGBM.
3. Generate SHAP explanations and calibration curves.
4. Validate against clinical acceptance criteria before promotion.
5. Deploy behind versioned inference interfaces.
6. Monitor data drift, prediction drift, adverse outcome review, and override rates.

## Required Artifacts

- Dataset card.
- Model card.
- Bias and subgroup analysis.
- Clinical validation report.
- Cybersecurity review.
- Release approval.
- Rollback plan.

## Drift Signals

- Medication distribution shift.
- ADE term distribution shift.
- Age and comorbidity distribution shift.
- Model confidence calibration decay.
- Increase in human overrides.

