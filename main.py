import asyncio
import time

async def worker(name, delay):
    print(f"task {name}, started... .")
    await asyncio.sleep(delay)
    return f"task {name}, finished."

async def main():
    start = time.perf_counter()
    task_a = asyncio.create_task(worker("a", 2))
    task_b = asyncio.create_task(worker("b", 3))
    task_c = asyncio.create_task(worker("c", 4))
    resault = await asyncio.gather(task_a,
                   task_b,
                   task_c)
    end = time.perf_counter()
    print(f"resault is returned in {round(end - start, 2)}:\n{resault}")

asyncio.run(main())