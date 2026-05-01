# Semester Project Checklist (From PDF)

## 1) Must-Have Implementation
- [x] Baseline algorithm: Apriori (candidate generation, pruning, support counting).
- [x] Contemporary-style comparator: vertical format frequent itemset miner (`VerticalBitsetFIM`).
- [x] Multiple `min_support` runs.
- [x] Metrics capture:
  - [x] Execution time
  - [x] Memory usage
  - [x] # frequent itemsets
  - [x] # candidates (Apriori)
  - [x] Speedup vs Apriori
- [x] Repeat experiments >= 3 and average.
- [x] Plot scalability behavior vs `min_support`.

## 2) Required Datasets
- [x] Connect
- [x] Chess
- [x] Accidents
- [x] Auto-download helper from FIMI source

## 3) Optimization Requirement (At least two)
Implemented in this codebase:
- [x] Optimization A: Vertical tid-list representation to avoid repeated full scans.
- [x] Optimization B: Intersection-based counting with recursive prefix-growth (ECLAT-style expansion).

Optional extensions to score higher:
- [ ] Parallel support counting
- [ ] Bitmap compression
- [ ] Partition-based mining

## 4) Deliverables Mapping
- [x] Runnable Python code (local + Colab-friendly)
- [x] Result CSV generation (`results/benchmark_results.csv`)
- [x] Plot generation (`results/plots/*.png`)
- [x] Experiment script (`run_experiments.py`)
- [x] Report structure guide in README
- [ ] IEEE final report write-up
- [ ] Literature review with >=5 papers, total refs >=8
- [ ] Viva preparation notes

## 5) Integrity & Reproducibility
- [x] No hardcoded environment assumptions
- [x] Requirements file provided
- [x] Command-line parameters for datasets/support/repeats
- [x] Deterministic processing order where applicable

