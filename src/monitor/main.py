import asyncio
import aiohttp
from monitor.worker import check_url



async def main():
    async with aiohttp.ClientSession() as session:
        result = await check_url(session, "https://192.168.1.1/")
        print(result)

if __name__ == "__main__":
    asyncio.run(main())