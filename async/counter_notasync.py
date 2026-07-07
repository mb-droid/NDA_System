import time

def count():
    print("One")
    time.sleep(1)
    print("Two")
    time.sleep(1)


def main():
    count()
    count()
    count()

if __name__ == "__main__":
    start = time.perf_counter()
    main()
    print(f"{time.perf_counter() - start} seconds")