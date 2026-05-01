# Frequent Itemset Mining Semester Project (Python)

This project implements a full experimental pipeline for your semester project:
- Baseline: **Apriori**
- Comparator: **VerticalBitsetFIM** (ECLAT-style vertical tid-list method; a modern optimization direction)
- Benchmarking on **Connect**, **Chess**, and **Accidents**
- Metrics + plots required by your project brief
- Colab-friendly execution path

## Project Structure

- `src/apriori.py` - Apriori implementation
- `src/vertical_bitset_fim.py` - Vertical-format frequent itemset mining
- `src/experiments.py` - Repeat runs, averaging, speedup computation
- `src/metrics.py` - timing and memory helpers
- `src/datasets.py` - FIMI dataset downloader
- `src/plotting.py` - chart generation
- `run_experiments.py` - single command benchmark runner
- `docs/PROJECT_CHECKLIST.md` - requirement coverage checklist

## Setup (Local)

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
```

Run full benchmark:

```bash
python run_experiments.py --download --min-supports 0.2 0.1 0.05 --repeats 3
```

Outputs:
- CSV: `results/benchmark_results.csv`
- Figures: `results/plots/*.png`

## Setup (Google Colab)

Use these cells in Colab:

```python
!git clone <YOUR_REPO_URL>
%cd <YOUR_REPO_FOLDER>
!pip install -r requirements.txt
!python run_experiments.py --download --min-supports 0.2 0.1 0.05 --repeats 3
```

To download outputs in Colab:

```python
from google.colab import files
files.download("results/benchmark_results.csv")
```

## Feature Coverage Against PDF

Implemented:
1. Apriori baseline with candidate counting.
2. Comparator algorithm with modern optimization style (vertical representation + intersections).
3. Experiments across multiple support thresholds.
4. Required metrics: time, memory, frequent itemsets, candidates, speedup, scalability plots.
5. Repeat runs and averaging (default = 3).
6. Real benchmark datasets (Connect/Chess/Accidents) with downloader.

Still required for submission package (non-code):
1. IEEE double-column report.
2. Literature review (>= 5 papers, including Apriori + your selected 2022+ paper).
3. Total references >= 8 (IEEE style).
4. Viva prep and contribution statement.

## Important Note for “2022 onward” Requirement

Your brief asks to select and cite one algorithm from 2022+ literature.  
This repository gives you a complete **experimental framework and implementation baseline**.  
You should map `VerticalBitsetFIM` to a specific 2022+ paper in your report (or replace it with a direct implementation of your chosen paper using the same interfaces in `src/experiments.py`).

## Suggested Next Step

If you want, the next step is:
1. You share the specific 2022+ paper title/link you want to use.
2. I adapt `VerticalBitsetFIM` to match that paper's exact pseudocode and add paper-specific ablation/metrics.

