from __future__ import annotations

import argparse
from pathlib import Path

from src.datasets import download_benchmark_datasets
from src.experiments import run_benchmark_suite
from src.plotting import export_plots


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run frequent itemset mining benchmark suite.")
    parser.add_argument(
        "--datasets",
        nargs="*",
        default=["data/connect.dat", "data/chess.dat", "data/accidents.dat"],
        help="Paths to transactional datasets.",
    )
    parser.add_argument(
        "--min-supports",
        nargs="*",
        type=float,
        default=[0.2, 0.1, 0.05],
        help="Minimum support ratios.",
    )
    parser.add_argument("--repeats", type=int, default=3, help="Number of repeated runs for averaging.")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Download standard FIMI benchmark datasets to ./data first.",
    )
    parser.add_argument("--out-csv", default="results/benchmark_results.csv", help="CSV output path.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.download:
        download_benchmark_datasets("data")

    df = run_benchmark_suite(args.datasets, min_supports=args.min_supports, repeats=args.repeats)
    out_csv = Path(args.out_csv)
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    export_plots(df, "results/plots")
    print(f"Saved results to: {out_csv}")
    print("Saved plots under: results/plots")


if __name__ == "__main__":
    main()

