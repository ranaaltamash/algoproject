from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .io_utils import ensure_dir


def _plot_metric(df: pd.DataFrame, dataset: str, metric: str, y_label: str, output_dir: str | Path) -> None:
    subset = df[df["dataset"] == dataset]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for algorithm, grp in subset.groupby("algorithm"):
        ax.plot(grp["min_support"], grp[metric], marker="o", label=algorithm)

    ax.set_title(f"{dataset}: {y_label} vs min_support")
    ax.set_xlabel("min_support")
    ax.set_ylabel(y_label)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend()
    fig.tight_layout()
    out = ensure_dir(output_dir) / f"{dataset}_{metric}.png"
    fig.savefig(out, dpi=160)
    plt.close(fig)


def export_plots(df: pd.DataFrame, output_dir: str | Path = "results/plots") -> None:
    for dataset in sorted(df["dataset"].unique()):
        _plot_metric(df, dataset, "avg_time_sec", "Average Time (s)", output_dir)
        _plot_metric(df, dataset, "avg_peak_mem_mb", "Average Peak Memory (MB)", output_dir)
        _plot_metric(df, dataset, "frequent_itemsets", "Frequent Itemsets Count", output_dir)
        _plot_metric(df, dataset, "speedup_vs_apriori", "Speedup vs Apriori", output_dir)

