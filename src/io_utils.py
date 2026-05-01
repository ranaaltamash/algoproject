from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Sequence, Set


def load_transactions(path: str | Path, delimiter: str = " ") -> List[Set[str]]:
    """Load a transactional text dataset where each line is a transaction."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Dataset not found: {p}")

    transactions: List[Set[str]] = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            items = [x for x in line.split(delimiter) if x]
            transactions.append(set(items))
    return transactions


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def save_lines(path: str | Path, lines: Iterable[str]) -> None:
    p = Path(path)
    with p.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(f"{line}\n")


def itemset_to_key(itemset: Sequence[str]) -> str:
    return "{" + ", ".join(itemset) + "}"

