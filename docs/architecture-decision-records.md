# Architecture Decision Records

## ADR-001: Modular Scientific Backend

Status: Accepted

The backend uses FastAPI with domain modules for molecular prediction, pharmacovigilance, knowledge graph analytics, polypharmacy, clinical NLP, explainability, and regulatory validation. This keeps regulated scientific logic auditable and independently testable.

## ADR-002: Demonstration Models With Production Contracts

Status: Accepted

The initial platform ships deterministic demonstration models and schemas instead of opaque pretrained artifacts. This enables tests, documentation, and API integration while preserving clear seams for validated PyTorch, TensorFlow, DeepChem, XGBoost, and LightGBM models.

## ADR-003: MLOps-Ready Layout

Status: Accepted

MLflow, DVC, Airflow, model cards, benchmark definitions, and data dictionaries are represented from the start so model lifecycle governance is not bolted on after scientific development.

## ADR-004: Security by Design

Status: Accepted

RBAC, audit logs, secret configuration, security headers, and privacy notices are included in the baseline. Production environments must add managed identity, encrypted persistence, MFA providers, centralized audit export, and formal DPIA records.

