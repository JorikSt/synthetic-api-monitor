from dataclasses import dataclass


@dataclass
class Answer:
    url: str
    latency_ms: float | None 
    status_code: int | None
    error: str | None = None

@dataclass
class AnalysisResult:
    url: str
    status: str
    reason: str | None = None
    