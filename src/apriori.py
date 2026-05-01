from __future__ import annotations

from collections import defaultdict
from itertools import combinations
from typing import Dict, FrozenSet, Iterable, List, Set, Tuple


Itemset = FrozenSet[str]
SupportMap = Dict[Itemset, int]


def _generate_candidates(prev_level: List[Itemset], k: int) -> Set[Itemset]:
    candidates: Set[Itemset] = set()
    prev_set = set(prev_level)
    n = len(prev_level)
    for i in range(n):
        for j in range(i + 1, n):
            union_set = prev_level[i] | prev_level[j]
            if len(union_set) != k:
                continue
            if all(frozenset(s) in prev_set for s in combinations(union_set, k - 1)):
                candidates.add(union_set)
    return candidates


def run_apriori(
    transactions: List[Set[str]],
    min_support_count: int,
) -> Tuple[SupportMap, Dict[int, int]]:
    """Return frequent itemsets and candidate counts per level."""
    item_counts: defaultdict[Itemset, int] = defaultdict(int)
    for t in transactions:
        for item in t:
            item_counts[frozenset([item])] += 1

    frequent: SupportMap = {}
    level = sorted([i for i, c in item_counts.items() if c >= min_support_count], key=lambda x: tuple(x))
    for itemset in level:
        frequent[itemset] = item_counts[itemset]

    k = 2
    candidate_counts: Dict[int, int] = {1: len(item_counts)}
    while level:
        candidates = _generate_candidates(level, k)
        candidate_counts[k] = len(candidates)
        if not candidates:
            break

        counts: defaultdict[Itemset, int] = defaultdict(int)
        for t in transactions:
            for c in candidates:
                if c.issubset(t):
                    counts[c] += 1

        level = sorted([c for c, v in counts.items() if v >= min_support_count], key=lambda x: tuple(x))
        for itemset in level:
            frequent[itemset] = counts[itemset]
        k += 1

    return frequent, candidate_counts

