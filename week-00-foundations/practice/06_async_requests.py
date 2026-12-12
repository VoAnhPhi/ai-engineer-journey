import asyncio
import time

import httpx

URL = "https://672a15f3976a834dd0221493.mockapi.io/api/v1/product"
NUMBER_OF_REQUESTS = 10


async def fetch(client: httpx.AsyncClient) -> int:
    response = await client.get(URL)
    return response.status_code


async def one_by_one() -> list[int]:
    async with httpx.AsyncClient() as client:
        results = []
        for _ in range(NUMBER_OF_REQUESTS):
            results.append(await fetch(client))
        return results


async def all_at_once() -> list[int]:
    async with httpx.AsyncClient() as client:
        return await asyncio.gather(*(fetch(client) for _ in range(NUMBER_OF_REQUESTS)))


print(f"--- {NUMBER_OF_REQUESTS} request tuần tự ---")
start = time.perf_counter()
statuses = asyncio.run(one_by_one())
print(f"Status: {statuses}")
print(f"Mất {time.perf_counter() - start:.2f} giây")

print(f"\n--- {NUMBER_OF_REQUESTS} request song song ---")
start = time.perf_counter()
statuses = asyncio.run(all_at_once())
print(f"Status: {statuses}")
print(f"Mất {time.perf_counter() - start:.2f} giây")
