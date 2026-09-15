from concurrent.futures import ProcessPoolExecutor
import time

def compute_sum(n: int) -> int:
    return sum(i * i for i in range(n))

if __name__ == "__main__":
    numbers = [8_000_000, 8_000_000, 8_000_000, 8_000_000]
    
    # 1. Sequential Benchmark
    t0 = time.perf_counter()
    seq_results = [compute_sum(n) for n in numbers]
    t1 = time.perf_counter()
    print(f"Sequential Time: {t1 - t0:.2f} seconds")

    # 2. Parallel Benchmark (bypasses GIL across CPU cores)
    t2 = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as executor:
        par_results = list(executor.map(compute_sum, numbers))
    t3 = time.perf_counter()
    print(f"Parallel Time:   {t3 - t2:.2f} seconds")

    assert seq_results == par_results
