# Production Readiness Checklist

## Security

- Replace all development secrets with values managed by AWS Secrets Manager, Azure Key Vault, GCP Secret Manager, HashiCorp Vault, or equivalent.
- Enforce MFA through the identity provider.
- Enable centralized audit log export to a SIEM.
- Use KMS-managed encryption for databases, object storage, model artifacts, and backups.
- Terminate TLS at a hardened ingress or load balancer and enforce HTTPS-only traffic.
- Run SAST, dependency scanning, container scanning, secret scanning, and penetration testing before release.

## Regulatory and Privacy

- Complete DPIA and data processing records for LGPD/GDPR.
- Classify all datasets by sensitivity, source license, provenance, and allowed use.
- Validate retention schedules and data subject rights processes.
- Document model intended use, contraindications, limitations, and human oversight.

## Scientific Validation

- Replace deterministic demo models with locked, versioned, externally validated model artifacts.
- Register datasets and model artifacts through DVC and MLflow.
- Validate against MoleculeNet, DeepChem benchmarks, FAERS/OpenFDA temporal splits, and external holdout datasets.
- Maintain model cards, calibration reports, uncertainty analysis, and performance drift monitors.

## Operations

- Deploy PostgreSQL and Redis as managed services or hardened stateful workloads.
- Add OpenTelemetry traces, metrics, logs, and alerting.
- Define backup, restore, disaster recovery, and incident response procedures.
- Use blue/green or canary deployment for model and API releases.
