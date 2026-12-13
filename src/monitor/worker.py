import time
import aiohttp
from monitor.models import Answer

async def check_url(session: aiohttp.ClientSession, url: str, timeout: float = 5.0) -> Answer:
    start_time = time.perf_counter()
    try:
        async with session.get(
            url,
            timeout=aiohttp.ClientTimeout(total=timeout)
        ) as response:
            delay = (time.perf_counter() - start_time) * 1000
            return Answer(url=url, status_code=response.status, latency_ms=round(delay, 2))
    except (aiohttp.ClientError, TimeoutError) as exc:
        delay = (time.perf_counter() - start_time) * 1000
        return Answer(url=url, status_code=None, latency_ms=round(delay, 2), error=f"{type(exc).__name__}:{exc}")