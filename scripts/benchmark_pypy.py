#!/usr/bin/env python3
"""
Benchmark script para comparar performance CPython vs PyPy.
"""

import time
import json
import asyncio

def benchmark_json():
    """Benchmark de parsing JSON."""
    data = {"price": 0.5170, "size": 12, "timestamp": 1234567890}
    json_str = json.dumps(data)
    
    iterations = 10000
    
    start = time.perf_counter()
    for _ in range(iterations):
        json.loads(json_str)
    end = time.perf_counter()
    
    avg_time_us = ((end - start) / iterations) * 1_000_000
    
    print(f"JSON parsing: {avg_time_us:.2f} μs per parse")
    return avg_time_us


def benchmark_dict_ops():
    """Benchmark de operações com dicionários."""
    iterations = 100000
    
    start = time.perf_counter()
    for i in range(iterations):
        d = {
            "mid": 0.5170,
            "bid": 0.5094,
            "ask": 0.5254,
            "spread": 0.016,
            "volatility": 0.0132,
            "delta": 0.00,
            "inventory": 0.00
        }
        d["spread"] = d["ask"] - d["bid"]
        _ = d.get("delta", 0.0)
    end = time.perf_counter()
    
    avg_time_us = ((end - start) / iterations) * 1_000_000
    
    print(f"Dict operations: {avg_time_us:.2f} μs per operation")
    return avg_time_us


async def benchmark_async():
    """Benchmark de operações async."""
    iterations = 10000
    
    async def dummy_task():
        await asyncio.sleep(0)
    
    start = time.perf_counter()
    tasks = [dummy_task() for _ in range(iterations)]
    await asyncio.gather(*tasks)
    end = time.perf_counter()
    
    avg_time_us = ((end - start) / iterations) * 1_000_000
    
    print(f"Async operations: {avg_time_us:.2f} μs per task")
    return avg_time_us


def main():
    """Executa todos os benchmarks."""
    print("=" * 60)
    print("PYTHON PERFORMANCE BENCHMARK")
    print("=" * 60)
    
    import sys
    print(f"Python: {sys.version}")
    print(f"Implementation: {sys.implementation.name}")
    print()
    
    json_time = benchmark_json()
    dict_time = benchmark_dict_ops()
    
    # Async benchmark
    try:
        async_time = asyncio.run(benchmark_async())
    except Exception as e:
        print(f"Async benchmark failed: {e}")
        async_time = None
    
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"JSON parsing:     {json_time:.2f} μs")
    print(f"Dict operations: {dict_time:.2f} μs")
    if async_time:
        print(f"Async operations: {async_time:.2f} μs")
    print("=" * 60)


if __name__ == "__main__":
    main()

