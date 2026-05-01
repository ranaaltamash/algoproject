from __future__ import annotations

from collections import defaultdict
from typing import Dict, FrozenSet, List, Set, Tuple


Itemset = FrozenSet[str]
SupportMap = Dict[Itemset, int]


def _build_tid_lists(transactions: List[Set[str]]) -> Dict[str, Set[int]]:
    tid_lists: Dict[str, Set[int]] = defaultdict(set)
    for tid, transaction in enumerate(transactions):
        for item in transaction:
            tid_lists[item].add(tid)
    return tid_lists


def _eclat_expand(
    prefix: Itemset,
    suffixes: List[Tuple[str, Set[int]]],
    min_support_count: int,
    frequent: SupportMap,
) -> None:
    for i, (item, tid_list) in enumerate(suffixes):
        new_itemset = prefix | frozenset([item])
        support = len(tid_list)
        if support < min_support_count:
            continue
        frequent[new_itemset] = support

        next_suffixes: List[Tuple[str, Set[int]]] = []
        for j in range(i + 1, len(suffixes)):
            next_item, next_tids = suffixes[j]
            inter = tid_list & next_tids
            if len(inter) >= min_support_count:
                next_suffixes.append((next_item, inter))
        _eclat_expand(new_itemset, next_suffixes, min_support_count, frequent)


def run_vertical_bitset_fim(
    transactions: List[Set[str]],
    min_support_count: int,
) -> SupportMap:
    """
    Vertical tid-list FIM (ECLAT-style).
    This stands in as a modern optimization direction used in recent FIM literature:
    fewer rescans and intersection-based support counting.
    """
    tid_lists = _build_tid_lists(transactions)
    items = sorted(
        [(item, tids) for item, tids in tid_lists.items() if len(tids) >= min_support_count],
        key=lambda x: x[0],
    )
    frequent: SupportMap = {}
    _eclat_expand(frozenset(), items, min_support_count, frequent)
    return frequent

