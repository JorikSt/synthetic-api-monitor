from monitor.models import Answer, AnalysisResult


def analyze(answer: Answer, max_latency_ms: float = 1000.0) -> AnalysisResult:
    
    if (answer.status_code is None) or (answer.error is not None) or (answer.status_code >= 400) or (answer.latency_ms is None):
        analyzed_answer = AnalysisResult(url=answer.url, status='DOWN')
        if answer.error is not None:
            analyzed_answer.reason = answer.error
        elif answer.status_code is None:
            analyzed_answer.reason = 'Missing status code'
        elif answer.status_code >= 400:
            analyzed_answer.reason = f'HTTP {answer.status_code}'
        else:
            analyzed_answer.reason = 'Missing latency'
    elif answer.latency_ms > max_latency_ms:
        analyzed_answer = AnalysisResult(url=answer.url, status='DEGRADED')
        analyzed_answer.reason = f'Latency {answer.latency_ms} ms exceeds {max_latency_ms} ms'
    else:
        analyzed_answer = AnalysisResult(url=answer.url, status='UP')
    return analyzed_answer
        