import asyncio
import time

async def fetch_price(symbol: str, delay: float) -> dict[str, float]:
    await asyncio.sleep(delay)
    return {"symbol": symbol, "price": 100.0 + delay}

async def main():
    start = time.perf_counter()
    tasks = [fetch_price("AAPL", 0.5), fetch_price("MSFT", 0.2), fetch_price("GOOG", 0.3)]
    result = await asyncio.gather(*tasks)
    elapsed = time.perf_counter() - start
    print(f"Result: {result}")
    print(f"Total time elapsed: {elapsed:.2f}s")  # ~0.50s
    return result

if __name__ == "__main__":
    res = asyncio.run(main())
