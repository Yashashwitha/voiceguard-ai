
import json
import time
from pathlib import Path

from voiceguard.auditor import Auditor
from voiceguard.io import load_calls


def run_benchmark(input_path: str, iterations: int = 1000):
    calls = load_calls(input_path)
    auditor = Auditor()

    if not calls:
        print("No calls found in input file.")
        return

    total_calls = len(calls) * iterations

    start_time = time.perf_counter()

    for _ in range(iterations):
        for call in calls:
            auditor.audit(call)

    end_time = time.perf_counter()

    elapsed = end_time - start_time
    calls_per_second = total_calls / elapsed
    average_time_ms = (elapsed / total_calls) * 1000

    print("\nVOICEGUARD PERFORMANCE BENCHMARK")
    print("--------------------------------")
    print(f"Sample calls per iteration: {len(calls)}")
    print(f"Iterations: {iterations}")
    print(f"Total calls processed: {total_calls}")
    print(f"Total execution time: {elapsed:.4f} seconds")
    print(f"Calls per second: {calls_per_second:.2f}")
    print(f"Average time per call: {average_time_ms:.4f} ms")


if __name__ == "__main__":
    run_benchmark("data/sample_calls.json", iterations=25000)