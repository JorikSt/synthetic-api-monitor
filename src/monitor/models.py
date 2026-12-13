from dataclasses import dataclass


@dataclass
class Answer:
    url: str
    latency_ms: float | None 
    status_code: int | None
    error: str | None = None