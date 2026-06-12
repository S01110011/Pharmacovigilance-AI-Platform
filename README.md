# Pharmacovigilance AI Platform

Enterprise-grade reference implementation for pharmacovigilance, geriatric polypharmacy analysis, clinical decision support, medical AI evaluation, and regulated healthcare analytics.

The platform is inspired by the scientific theme of pharmacovigilance in older adults and polypharmacy, then extends it into a modern software architecture suitable for hospitals, clinics, regulators, research groups, and healthcare AI product teams.

## What Is Included

- FastAPI backend with clean domain services for adverse event detection, causality, Beers criteria, polypharmacy, drug interactions, clinical decision support, healthcare NLP, and LLM evaluation.
- Next.js dashboard for executive pharmacovigilance monitoring.
- PostgreSQL, Redis, and RabbitMQ ready Docker Compose stack.
- Kubernetes manifests and Helm chart skeleton.
- Synthetic geriatric pharmacovigilance dataset.
- Tests for the core clinical engines and API smoke paths.
- Regulatory, security, architecture, roadmap, SaaS, and scientific documentation.

## Quick Start

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

### Full Local Stack

```bash
docker compose up --build
```

## Core API Example

```bash
curl -X POST http://localhost:8000/api/v1/cases/analyze ^
  -H "Content-Type: application/json" ^
  -d @data/sample_case.json
```

## Regulatory Positioning

This repository is a production-ready reference baseline, not a certified medical device. Before clinical deployment, organizations must perform local validation, data protection impact assessment, clinical safety review, software lifecycle validation, cybersecurity risk assessment, and regulatory classification.

