"""Exact, cutoff-aware enumeration of low-rank flats of the Q6 graphic matroid.

The six-cube is represented by vertices 0..63; an edge joins v to v ^ (1 << i).
A graphic flat is determined by the connected-component partition of a spanning
subgraph: it contains every cube edge whose endpoints lie in the same block.
"""
from __future__ import annotations

from collections import defaultdict
from typing import Dict, Iterable, List, Tuple

N_VERTICES = 64
N_AXES = 6
Partition = Tuple[int, ...]


def _canonicalize(labels: Iterable[int]) -> Partition:
    """Relabel blocks by first appearance, producing a unique partition key."""
    remap: Dict[int, int] = {}
    out = []
    for label in labels:
        if label not in remap:
            remap[label] = len(remap)
        out.append(remap[label])
    return tuple(out)


def _merge_adjacent_blocks(partition: Partition) -> Iterable[Partition]:
    """Yield every distinct partition obtained by merging adjacent blocks."""
    # Only pairs of blocks joined by a cube edge can be merged in one step.
    adjacent = set()
    for v, block in enumerate(partition):
        for axis in range(N_AXES):
            other = partition[v ^ (1 << axis)]
            if block != other:
                adjacent.add((min(block, other), max(block, other)))
    for a, b in sorted(adjacent):
        yield _canonicalize(a if x == b else x for x in partition)


def enumerate_graphic_flats(max_rank: int = 3,
                            max_flats_per_rank: int = 50_000) -> List[dict]:
    """Enumerate rank strata, reporting exact counts or explicit lower bounds.

    The rank-k flats correspond to connected-component partitions with
    64-k blocks. A cap applies independently to each stratum. If the next
    stratum exceeds the cap, its reported count is a strict lower bound and
    enumeration stops; earlier completed strata remain exact.
    """
    if not 0 <= max_rank <= 63:
        raise ValueError("max_rank must lie between 0 and 63")
    if max_flats_per_rank < 1:
        raise ValueError("max_flats_per_rank must be positive")

    frontier = {tuple(range(N_VERTICES))}
    results = [{"rank": 0, "count": 1, "exact": True}]
    for rank in range(1, max_rank + 1):
        next_frontier = set()
        truncated = False
        for partition in frontier:
            for candidate in _merge_adjacent_blocks(partition):
                next_frontier.add(candidate)
                if len(next_frontier) > max_flats_per_rank:
                    truncated = True
                    break
            if truncated:
                break
        if truncated:
            results.append({
                "rank": rank,
                "count": len(next_frontier),
                "exact": False,
                "lower_bound": True,
                "cap": max_flats_per_rank,
            })
            break
        results.append({"rank": rank, "count": len(next_frontier), "exact": True})
        frontier = next_frontier
        if not frontier:
            break
    return results


def main() -> None:
    for row in enumerate_graphic_flats():
        qualifier = "=" if row["exact"] else ">"
        print(f"rank {row['rank']}: count {qualifier} {row['count']}")


if __name__ == "__main__":
    main()
