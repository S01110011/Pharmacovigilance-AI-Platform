# Model Card: Deterministic Reference Baseline

## Intended Use

Software validation, API integration, explainability payload testing, and portfolio demonstration.

## Not Intended For

Clinical decision support, regulatory submission, patient-specific prescribing, or final medicinal chemistry decisions.

## Inputs

- SMILES string.
- Compound identifier.

## Outputs

- QSAR activity proxy.
- ADMET score.
- Toxicity, hERG, CYP450, solubility, oral bioavailability, confidence, and uncertainty.

## Limitations

The baseline is rule-based and deterministic. It must be replaced with validated models trained on curated datasets before production scientific use.

