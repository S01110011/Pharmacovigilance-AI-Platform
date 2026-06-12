# Administrator Manual

## Roles

- Admin: manages tenant settings, identity providers, integrations, and retention.
- Auditor: reads audit events and validation evidence.
- Safety Lead: configures signal thresholds and worklists.
- Research Lead: manages deidentified datasets and model evaluations.

## Operations

- Rotate secrets quarterly and immediately after suspected exposure.
- Review dependency and container scan findings before release.
- Validate backup restoration every quarter.
- Monitor ADE queue latency, API error rate, database saturation, and model drift.
- Approve rule-base changes through change control.

## Audit Trail

Every clinical decision support output should preserve input hash, rule/model version, timestamp, actor, resulting findings, recommendations, and override reason.

