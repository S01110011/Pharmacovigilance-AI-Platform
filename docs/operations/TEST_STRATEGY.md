# Test Strategy

## Target

The requested target is 95 percent coverage for production releases. The repository starts with focused executable tests and CI gates, then should raise `--cov-fail-under` as modules mature.

## Test Types

- Unit tests: deterministic engines, rule mappings, scoring, and response schemas.
- Integration tests: API endpoints, persistence, queue publishing, authentication, audit trail.
- E2E tests: dashboard workflows, worklist triage, report export.
- Security tests: dependency scanning, SAST, DAST, authorization matrix, secret scanning.
- Performance tests: case analysis throughput, dashboard latency, queue latency, database saturation.

## Validation

Clinical safety tests must include expected rationale and recommendations, not only numeric outputs.

