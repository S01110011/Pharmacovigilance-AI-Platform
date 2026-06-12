# Pharmaceutical AI Discovery Platform

Industrial-grade reference platform for AI-assisted drug discovery, molecular safety assessment, pharmacovigilance, clinical NLP, knowledge graphs, explainable AI, and MLOps.

Repository: `https://github.com/S01110011/Pharmacovigilance-AI-Platform`

The project is inspired by the scientific scope of *Artificial Intelligence in Drug Discovery* (Expert Opinion on Drug Discovery, DOI: `10.1080/17460441.2021.1909567`) and is organized as a professional portfolio system for pharma, biotech, CRO, translational medicine, and healthcare AI teams.

## Capabilities

- Molecular property prediction: QSAR, ADMET, toxicity, solubility, oral bioavailability, hERG risk, CYP450 interaction.
- Drug discovery AI: molecular embeddings, graph-inspired featurization, transformer-ready tokenization, virtual screening, similarity search, and repurposing ranking.
- Explainable AI: feature attribution, SHAP/LIME-compatible payloads, attention maps, confidence, and uncertainty estimation.
- Knowledge graph: drugs, diseases, genes, proteins, pathways, adverse events, and evidence edges.
- Pharmacovigilance: FAERS/OpenFDA-ready ingestion contracts, ROR, PRR, Bayesian signal scoring, WHO-UMC-inspired causality, and adverse event classification.
- Polypharmacy: drug-drug interaction flags, Beers Criteria, STOPP/START style rules, renal dose adjustment, and geriatric risk scoring.
- Clinical NLP: adverse event and medication extraction, ICD/SNOMED mapping stubs, and FHIR-compatible output.

## Repository Layout

```text
docs/        Scientific, product, regulatory, and engineering documentation
backend/     FastAPI service, domain modules, API schemas, security and audit
frontend/    Next.js dashboard
ml/          Training, inference, feature engineering, model cards, benchmarks
data/        Example datasets and dictionaries
models/      Lightweight model metadata and demo artifacts
tests/       Unit and integration tests
notebooks/   Research notebooks placeholder
infra/       Docker, Kubernetes, Terraform, Airflow, MLflow, DVC
scripts/     Developer and release automation
.github/     CI/CD workflows and governance templates
```

## Quick Start

```bash
cp .env.example .env
docker compose -f infra/docker-compose.yml up --build
```

Backend API:

- Health: `http://localhost:8000/health`
- API docs: `http://localhost:8000/docs`

Frontend dashboard:

- `http://localhost:3000`

## Local Backend Development

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --reload
```

## Quality Targets

- 90%+ unit and integration test coverage target.
- Static checks: Ruff, Black, Mypy.
- Security: RBAC, audit logs, secret hygiene, OWASP-oriented headers, encryption-ready configuration.
- CI/CD: tests, linting, type checking, dependency scan, container scan, and release automation.

## Scientific Validation

The repository includes validation-oriented reports and reproducible demo endpoints. Production deployments should replace demonstration rules/models with validated datasets, locked model artifacts, external audit trails, and regulated model lifecycle controls.

## Production Notice

This repository is suitable for professional demonstration, architecture review, and software validation workflows. It does not ship clinically validated predictive models and must not be used for patient care, prescribing, or regulated submissions without independent model validation, data governance approval, cybersecurity review, and quality management controls.
