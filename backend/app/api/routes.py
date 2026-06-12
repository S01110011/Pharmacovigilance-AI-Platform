from fastapi import APIRouter

from app.domain.models import CaseAnalysis, CaseInput, LLMAnswer, LLMEvaluation
from app.services.engines import CaseAnalysisService, LLMEvaluationEngine

router = APIRouter(prefix="/api/v1", tags=["pharmacovigilance"])
case_service = CaseAnalysisService()
llm_engine = LLMEvaluationEngine()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "pharmacovigilance-ai-platform"}


@router.post("/cases/analyze", response_model=CaseAnalysis)
def analyze_case(case: CaseInput) -> CaseAnalysis:
    return case_service.analyze(case)


@router.post("/llm/evaluate", response_model=LLMEvaluation)
def evaluate_llm_answer(answer: LLMAnswer) -> LLMEvaluation:
    return llm_engine.evaluate(answer)

