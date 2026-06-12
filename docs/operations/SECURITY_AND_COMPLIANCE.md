# Security And Compliance

## Security Controls

- Identity: OAuth2/OIDC integration, JWT access tokens, MFA for privileged users, and RBAC.
- Authorization: least privilege roles for clinician, safety reviewer, researcher, admin, and auditor.
- Data protection: encryption in transit with TLS 1.2+, encryption at rest with AES-256 managed keys, and field-level protection for direct identifiers.
- Auditability: immutable append-only audit events, actor attribution, timestamping, decision rationale, model version, and hash chaining.
- Privacy: data minimization, pseudonymization, retention policies, consent/provenance tracking, and DPIA support.
- Application security: OWASP ASVS aligned controls, input validation, dependency scanning, SAST, container scanning, and secret management.
- Operational security: OpenTelemetry traces, Prometheus metrics, structured logs, alerting, incident response playbooks, and backup restore testing.

## Regulatory Mapping

| Framework | Platform Control |
| --- | --- |
| FDA software validation | requirements traceability, test evidence, release approvals |
| EMA and WHO pharmacovigilance | case processing, causality rationale, safety signal review |
| ISPE GAMP 5 | risk-based validation, configuration control, audit trail |
| HIPAA | access control, audit logs, encryption, minimum necessary data |
| LGPD | lawful basis, subject rights workflow, retention and deletion controls |
| ISO 27001 | ISMS-aligned asset, risk, supplier, and incident controls |
| ISO 27701 | privacy governance and PII processor/controller controls |
| NIST CSF | identify, protect, detect, respond, recover lifecycle |

## Clinical Safety Boundary

The platform provides clinical decision support and research tooling. It must not be deployed as autonomous medical decision software without local regulatory assessment, clinical validation, hazard analysis, post-market surveillance, and accountable human oversight.

