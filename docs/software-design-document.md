# Software Design Document

## Purpose

The platform supports early drug discovery and post-market safety workflows by combining molecular AI, knowledge graph reasoning, pharmacovigilance analytics, clinical NLP, and regulatory-quality documentation.

## Users

- Medicinal chemists performing virtual screening and lead optimization.
- Pharmacovigilance scientists monitoring adverse event signals.
- Translational researchers connecting drugs, genes, pathways, and diseases.
- MLOps and compliance teams validating model behavior and auditability.

## Components

- API Gateway: FastAPI application exposing versioned scientific endpoints.
- Scientific Services: deterministic, testable domain services with ML-compatible contracts.
- Data Layer: SQLAlchemy-ready models, PostgreSQL target, Redis/Celery background execution.
- ML Layer: feature engineering, inference adapters, model registry metadata, benchmarks.
- Frontend: Next.js dashboard for molecular assessment, safety signal triage, and operational monitoring.
- Infra: Docker Compose for local operation, Kubernetes and Terraform skeletons for deployment.

## Non-Functional Requirements

- Reproducibility through explicit datasets, model cards, DVC, and MLflow.
- Security alignment with LGPD, GDPR, OWASP Top 10, RBAC, MFA-ready authentication, and audit logs.
- Observability through structured health endpoints and deployment manifests.

