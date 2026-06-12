# ADR 0001: Deterministic Rules Before ML

## Status

Accepted

## Context

Regulated healthcare systems require explainability, repeatability, and auditability. ML models are valuable but need validation, drift monitoring, model governance, and local clinical acceptance.

## Decision

The first production slice uses deterministic rules for Beers criteria, interactions, polypharmacy, causality, and LLM evaluation. ML models are introduced behind explicit service boundaries after validation.

## Consequences

- Clinical findings are explainable and testable.
- Coverage can expand through curated knowledge base updates.
- ML can improve sensitivity later without destabilizing core workflows.

