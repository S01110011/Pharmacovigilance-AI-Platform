# UML

```mermaid
classDiagram
  class CaseAnalysisService {
    +analyze(case) CaseAnalysis
  }
  class AdverseEventEngine {
    +classify(event) Severity
  }
  class CausalityEngine {
    +naranjo_score(event) int
    +classify(event) CausalityClass
  }
  class BeersCriteriaEngine {
    +evaluate(case) Finding[]
  }
  class PolypharmacyEngine {
    +evaluate(case) tuple
  }
  class DrugInteractionEngine {
    +evaluate(case) Finding[]
  }
  class ClinicalDecisionSupportEngine {
    +summarize(case, findings, poly_score) float
  }
  class HealthcareNLPEngine {
    +extract(text) dict
  }
  class LLMEvaluationEngine {
    +evaluate(answer) LLMEvaluation
  }
  CaseAnalysisService --> AdverseEventEngine
  CaseAnalysisService --> CausalityEngine
  CaseAnalysisService --> BeersCriteriaEngine
  CaseAnalysisService --> PolypharmacyEngine
  CaseAnalysisService --> DrugInteractionEngine
  CaseAnalysisService --> ClinicalDecisionSupportEngine
  CaseAnalysisService --> HealthcareNLPEngine
```

