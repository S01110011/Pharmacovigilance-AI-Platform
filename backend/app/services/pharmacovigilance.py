import math

from app.schemas import SignalRequest, SignalResponse


def analyze_signal(request: SignalRequest) -> SignalResponse:
    a, b, c, d = (request.a + 0.5, request.b + 0.5, request.c + 0.5, request.d + 0.5)
    ror = (a / b) / (c / d)
    prr = (a / (a + b)) / (c / (c + d))
    bayesian_signal = math.log2((a / (a + b)) / ((a + c) / (a + b + c + d)))
    triage = "urgent" if ror >= 4 and prr >= 3 else "review" if ror >= 2 or prr >= 2 else "monitor"
    category = "probable" if triage == "urgent" else "possible" if triage == "review" else "unassessable"
    return SignalResponse(
        drug=request.drug,
        adverse_event=request.adverse_event,
        ror=round(ror, 3),
        prr=round(prr, 3),
        bayesian_signal_score=round(bayesian_signal, 3),
        who_umc_category=category,
        triage_level=triage,
    )

