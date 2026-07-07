import asyncio

async def count():
    print("One")
    await asyncio.sleep(2)
    print("Two")
    await asyncio.sleep(2)


async def main():
    await asyncio.gather(count(), count(), count())


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    asyncio.run(main())
    elasped = time.perf_counter() - start
    print(f"executed in {elasped} sec")

