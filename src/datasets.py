from __future__ import annotations

from pathlib import Path
from urllib.request import urlretrieve

from .io_utils import ensure_dir


FIMI_DATASETS = {
    "connect": "https://fimi.uantwerpen.be/data/connect.dat",
    "chess": "https://fimi.uantwerpen.be/data/chess.dat",
    "retail": "https://fimi.uantwerpen.be/data/retail.dat",
}


def download_benchmark_datasets(target_dir: str | Path = "data") -> None:
    out_dir = ensure_dir(target_dir)
    for name, url in FIMI_DATASETS.items():
        out_path = out_dir / f"{name}.dat"
        if out_path.exists():
            continue
        urlretrieve(url, out_path)

