import asyncio
import time

async def timer(seconds, fun=None):
    print(f"working in times function for {seconds} seconds")
    await asyncio.sleep(0.5)
    print(f"Work complete on {seconds} seconds")
    return (f"I am done in {seconds} seconds")

async def funct1():
    print("inside funct1")
    await asyncio.sleep(1)
    print("end of funct1")

async def main():
    result1 = asyncio.create_task(timer(1, None))
    result2 = asyncio.create_task(timer(2, result1))
    asyncio.create_task(funct1())
    await result1
    await result2
    print(result1)
    print(result2)
    print(" I am done with all data")



if __name__ == "__main__":
    start_time = time.perf_counter()
    asyncio.run(main())
    # print(f"{time.perf_counter()-start_time} seconds")