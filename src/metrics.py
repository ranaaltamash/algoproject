from __future__ import annotations

import time
import tracemalloc
from dataclasses import dataclass
from typing import Any, Callable, Dict

import psutil


@dataclass
class RunMetrics:
    algorithm: str
    dataset: str
    min_support: float
    avg_time_sec: float
    avg_peak_mem_mb: float
    frequent_itemsets: int
    candidates_generated: int
    repeats: int


def timed_memory_run(fn: Callable[..., Any], *args: Any, **kwargs: Any) -> tuple[Any, float, float]:
    process = psutil.Process()
    start_rss = process.memory_info().rss
    tracemalloc.start()
    start = time.perf_counter()
    result = fn(*args, **kwargs)
    elapsed = time.perf_counter() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    end_rss = process.memory_info().rss

    peak_mb = max(peak / (1024 * 1024), (end_rss - start_rss) / (1024 * 1024), current / (1024 * 1024))
    return result, elapsed, peak_mb


def speedup_ratio(baseline_time: float, new_time: float) -> float:
    if new_time == 0:
        return float("inf")
    return baseline_time / new_time


def row_with_speedup(row: Dict[str, Any], baseline_time: float) -> Dict[str, Any]:
    out = dict(row)
    out["speedup_vs_apriori"] = speedup_ratio(baseline_time, row["avg_time_sec"])
    return out

