# Data Dictionary

## Molecular Records

| Field | Type | Description |
| --- | --- | --- |
| compound_id | string | Internal or source compound identifier |
| smiles | string | Canonical or submitted SMILES |
| target | string | Optional biological target |
| assay_type | string | Binding, functional, ADMET, toxicity, or safety assay |

## Pharmacovigilance Records

| Field | Type | Description |
| --- | --- | --- |
| drug | string | Suspect or concomitant drug |
| adverse_event | string | MedDRA-like adverse event term |
| a | integer | Reports with drug and event |
| b | integer | Reports with drug and without event |
| c | integer | Reports without drug and with event |
| d | integer | Reports without drug and without event |

## Knowledge Graph Entities

| Entity | Description |
| --- | --- |
| Drug | Approved, investigational, or repurposing candidate compound |
| Disease | Clinical indication or phenotype |
| Gene | Gene associated with mechanism or disease biology |
| Protein | Protein target or biomarker |
| Pathway | Mechanistic pathway |
| AdverseEvent | Safety event |

