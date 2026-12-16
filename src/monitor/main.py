import asyncio
import aiohttp
from monitor.worker import check_url
from monitor.analyzer import analyze

def load_urls(file_path: str) -> list[str]:
    with open(file=file_path, mode='r', encoding="utf-8") as urls:
        clean_urls = [url.strip() for url in urls 
        if url.strip() and not url.strip().startswith("#")]
        return clean_urls


async def main():
    clean_urls = load_urls("urls.txt")
    async with aiohttp.ClientSession() as session:
        tasks = [check_url(session, url=url) for url in clean_urls]
        result = await asyncio.gather(*tasks)

    for answer in result:
        analyzed_result = analyze(answer)
        print(analyzed_result)


if __name__ == "__main__":
    asyncio.run(main())