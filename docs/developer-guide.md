# Developer Guide

## Backend

The FastAPI app lives in `backend/app`. Domain logic is isolated under `backend/app/services` and should remain framework-light for testability.

## ML

The `ml` package contains feature extraction, inference adapters, benchmark definitions, and training entry points. Production model artifacts should be tracked through DVC and registered through MLflow.

## Frontend

The dashboard lives in `frontend` and uses Next.js, React, TypeScript, and Tailwind.

## Quality

Run:

```bash
pytest
ruff check backend ml tests
black --check backend ml tests
mypy backend ml
```

