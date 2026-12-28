"""Small bursts against test accounts. Run without the worker."""

import asyncio
from contextlib import AsyncExitStack
from math import ceil
from statistics import median
from time import perf_counter
from uuid import uuid4

import psutil
from sqlalchemy import text

from backend.config import Settings
from backend.main import create_app
from tests.test_quiz import account, client, setup


async def main():
    app = create_app(Settings(environment="test"))
    with app.state.engine.connect() as con:
        assert con.scalar(text("select current_database()")) == "biblion_test"
    proc = psutil.Process()
    async with AsyncExitStack() as stack:
        people = []
        for n in (1, 2, 5, 10):
            while len(people) < n:
                c = await stack.enter_async_context(client(app))
                await account(c)
                path, q, _ = await setup(app, c)
                people.append((c, path, q))

            async def request(c, path, q):
                t = perf_counter()
                r = await c.post(path + "/workflow", json=q | {"id": str(uuid4())})
                return (perf_counter() - t) * 1000, r.status_code

            proc.cpu_percent()
            start = perf_counter()
            results = []
            for _ in range(3):
                results.extend(
                    await asyncio.gather(*(request(*person) for person in people))
                )
            elapsed = perf_counter() - start
            durations = sorted(t for t, _ in results)
            print(
                n,
                len(results),
                sum(code != 200 for _, code in results),
                round(elapsed, 2),
                round(median(durations), 1),
                round(durations[ceil(0.95 * len(results)) - 1], 1),
                round(len(results) / elapsed, 2),
                proc.cpu_percent(),
                round(proc.memory_info().rss / 2**20, 1),
                flush=True,
            )
    app.state.engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
