from __future__ import annotations

from pathlib import Path
from statistics import mean
from typing import Dict, List

import pandas as pd

from .apriori import run_apriori
from .io_utils import load_transactions
from .metrics import row_with_speedup, timed_memory_run
from .vertical_bitset_fim import run_vertical_bitset_fim


def _min_support_count(transactions_len: int, min_support: float) -> int:
    return max(1, int(transactions_len * min_support))


def run_single_dataset(
    dataset_path: str | Path,
    min_supports: List[float],
    repeats: int = 3,
) -> pd.DataFrame:
    dataset_name = Path(dataset_path).stem
    transactions = load_transactions(dataset_path)
    results: List[Dict[str, float | int | str]] = []

    for min_sup in min_supports:
        min_count = _min_support_count(len(transactions), min_sup)

        apriori_times, apriori_mems = [], []
        apriori_itemsets_count = 0
        apriori_candidates_count = 0
        for _ in range(repeats):
            (freq, cands), t, m = timed_memory_run(run_apriori, transactions, min_count)
            apriori_times.append(t)
            apriori_mems.append(m)
            apriori_itemsets_count = len(freq)
            apriori_candidates_count = sum(cands.values())

        apriori_row = {
            "algorithm": "Apriori",
            "dataset": dataset_name,
            "min_support": min_sup,
            "avg_time_sec": mean(apriori_times),
            "avg_peak_mem_mb": mean(apriori_mems),
            "frequent_itemsets": apriori_itemsets_count,
            "candidates_generated": apriori_candidates_count,
            "repeats": repeats,
        }
        results.append(apriori_row)

        vb_times, vb_mems = [], []
        vb_itemsets_count = 0
        for _ in range(repeats):
            freq, t, m = timed_memory_run(run_vertical_bitset_fim, transactions, min_count)
            vb_times.append(t)
            vb_mems.append(m)
            vb_itemsets_count = len(freq)

        vb_row = {
            "algorithm": "VerticalBitsetFIM",
            "dataset": dataset_name,
            "min_support": min_sup,
            "avg_time_sec": mean(vb_times),
            "avg_peak_mem_mb": mean(vb_mems),
            "frequent_itemsets": vb_itemsets_count,
            "candidates_generated": 0,
            "repeats": repeats,
        }
        results.append(row_with_speedup(vb_row, apriori_row["avg_time_sec"]))
        results[-2]["speedup_vs_apriori"] = 1.0

    return pd.DataFrame(results)


def run_benchmark_suite(
    dataset_paths: List[str | Path],
    min_supports: List[float],
    repeats: int = 3,
) -> pd.DataFrame:
    frames = [run_single_dataset(path, min_supports=min_supports, repeats=repeats) for path in dataset_paths]
    return pd.concat(frames, ignore_index=True)

