import asyncio
import httpx

async def main():
    async with httpx.AsyncClient() as client:
        resp = await client.get('https://httpbin.org/get')
        print(resp)

asyncio.run(main())