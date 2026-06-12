# Architecture

## Style

The platform follows Clean Architecture, Domain Driven Design, API First delivery, event-driven integration, CQRS-compatible service boundaries, repository-based persistence, and dependency injection.

## Bounded Contexts

- Case Intake: receives case narratives, structured medication lists, events, labs, and provenance.
- Pharmacovigilance Engine: classifies ADE severity and signal priority.
- Causality: implements WHO-UMC compatible categories and Naranjo-style scoring.
- Geriatric Safety: applies Beers criteria, anticholinergic burden, and age-specific rules.
- Polypharmacy: classifies medicine burden, duplication, and medication review priority.
- Interactions: evaluates drug-drug, drug-food, and drug-disease risks.
- Clinical Decision Support: generates risk scores, recommendations, and escalation flags.
- Healthcare NLP: extracts medicines and event entities from free text.
- LLM Evaluation: scores medical AI responses for accuracy, safety, hallucination risk, completeness, explainability, and evidence support.
- Audit and Compliance: immutable decision records, model versions, user actions, and evidence trails.

## C4 Context

```mermaid
C4Context
title Pharmacovigilance AI Platform Context
Person(clinician, "Clinician", "Reviews medication safety risks")
Person(safety, "Drug Safety Officer", "Manages ADE signals")
Person(researcher, "Researcher", "Studies geriatric pharmacovigilance")
System(platform, "Pharmacovigilance AI Platform", "Medication safety, CDS, and LLM evaluation")
System_Ext(ehr, "EHR", "Patient and medication records")
System_Ext(regulator, "Regulatory Reporting", "Safety case exports")
Rel(clinician, platform, "Uses dashboard and CDS API")
Rel(safety, platform, "Reviews safety worklists")
Rel(researcher, platform, "Analyzes synthetic/deidentified cohorts")
Rel(ehr, platform, "FHIR/API integration")
Rel(platform, regulator, "Exports validated reports")
```

## C4 Container

```mermaid
C4Container
title Container View
System_Boundary(pv, "Platform") {
  Container(web, "Next.js Dashboard", "TypeScript", "Executive and clinical UI")
  Container(api, "FastAPI Backend", "Python", "API orchestration and domain services")
  ContainerDb(db, "PostgreSQL", "Relational DB", "Cases, patients, alerts, audit")
  Container(cache, "Redis", "Cache", "Risk summaries and sessions")
  Container(queue, "RabbitMQ", "Messaging", "Async case analysis events")
  Container(obs, "OpenTelemetry", "Observability", "Traces, logs, metrics")
}
Rel(web, api, "HTTPS JSON")
Rel(api, db, "SQLAlchemy")
Rel(api, cache, "Cache")
Rel(api, queue, "Publishes domain events")
Rel(api, obs, "Emits telemetry")
```

## Data Model

```mermaid
erDiagram
  PATIENT ||--o{ CASE : has
  CASE ||--o{ MEDICATION_EXPOSURE : includes
  CASE ||--o{ ADVERSE_EVENT : reports
  CASE ||--o{ CASE_FINDING : produces
  MEDICATION ||--o{ MEDICATION_EXPOSURE : referenced_by
  USER ||--o{ AUDIT_EVENT : performs
  CASE ||--o{ AUDIT_EVENT : audited_for
  LLM_EVALUATION ||--o{ LLM_SCORE : contains

  PATIENT {
    uuid id
    int age
    string sex
    bool renal_impairment
    bool hepatic_impairment
  }
  CASE {
    uuid id
    string source
    string status
    datetime received_at
  }
  MEDICATION {
    uuid id
    string normalized_name
    string rxnorm_code
  }
  ADVERSE_EVENT {
    uuid id
    string term
    string severity
    string causality
  }
  CASE_FINDING {
    uuid id
    string code
    string severity
    string recommendation
  }
  AUDIT_EVENT {
    uuid id
    string actor
    string action
    string hash
  }
```

## BPMN Flow

```mermaid
flowchart LR
  A["Case intake"] --> B["Normalize medications"]
  B --> C["NLP entity extraction"]
  C --> D["ADE severity analysis"]
  D --> E["Causality scoring"]
  E --> F["Beers/polypharmacy/interactions"]
  F --> G["CDS risk score"]
  G --> H{"Human review required?"}
  H -->|Yes| I["Safety worklist"]
  H -->|No| J["Auto archive with audit trail"]
  I --> K["Clinical decision and report"]
```

## Production Evolution

The deterministic engines are intentionally first-class. ML models such as XGBoost, LightGBM, Random Forest, BioBERT, ClinicalBERT, and MedAlpaca should be introduced behind stable interfaces after clinical validation, drift monitoring, model cards, and acceptance criteria are approved.

