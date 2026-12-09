"""Exact, cutoff-aware enumeration of low-rank flats of the Q6 graphic matroid.

The six-cube is represented by vertices 0..63; an edge joins v to v ^ (1 << i).
A graphic flat is determined by the connected-component partition of a spanning
subgraph: it contains every cube edge whose endpoints lie in the same block.
"""
from __future__ import annotations

from itertools import combinations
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


def _cube_adjacency_masks() -> List[int]:
    masks = [0] * N_VERTICES
    for v in range(N_VERTICES):
        for axis in range(N_AXES):
            masks[v] |= 1 << (v ^ (1 << axis))
    return masks


def _is_connected_subset(vertices: Tuple[int, ...],
                         adjacency: List[int]) -> bool:
    """Test connectivity of the induced cube subgraph on at most four vertices."""
    allowed = sum(1 << v for v in vertices)
    reached = 1 << vertices[0]
    frontier = reached
    while frontier:
        neighbors = 0
        pending = frontier
        while pending:
            bit = pending & -pending
            pending -= bit
            v = bit.bit_length() - 1
            neighbors |= adjacency[v]
        frontier = neighbors & allowed & ~reached
        reached |= frontier
    return reached == allowed


def count_rank3_graphic_flats() -> dict:
    """Count all rank-three graphic flats by their block-size partition.

    A rank-three flat partitions 64 vertices into connected blocks with total
    rank sum(|B|-1)=3. The only block-size types are 4, 3+2, and 2+2+2.
    Each partition is counted once, with no storage of the 1,160,560 objects.
    """
    adjacency = _cube_adjacency_masks()
    edges = [(v, v ^ (1 << axis))
             for v in range(N_VERTICES)
             for axis in range(N_AXES) if v < (v ^ (1 << axis))]

    # Type 4: one connected four-vertex block.
    count_4 = sum(
        1 for block in combinations(range(N_VERTICES), 4)
        if _is_connected_subset(block, adjacency)
    )

    # Type 3+2: a connected triple and a disjoint edge. Block sizes differ,
    # so the pair has a unique ordering and needs no symmetry divisor.
    connected_triples = [
        triple for triple in combinations(range(N_VERTICES), 3)
        if _is_connected_subset(triple, adjacency)
    ]
    count_3_2 = sum(
        1 for triple in connected_triples for edge in edges
        if not (set(triple).intersection(edge))
    )

    # Type 2+2+2: three pairwise vertex-disjoint edges. combinations()
    # already treats the three blocks as unordered.
    count_2_2_2 = 0
    for edge_triple in combinations(edges, 3):
        occupied = set()
        disjoint = True
        for edge in edge_triple:
            if occupied.intersection(edge):
                disjoint = False
                break
            occupied.update(edge)
        if disjoint:
            count_2_2_2 += 1

    total = count_4 + count_3_2 + count_2_2_2
    return {
        "rank": 3,
        "by_block_type": {
            "4": count_4,
            "3+2": count_3_2,
            "2+2+2": count_2_2_2,
        },
        "count": total,
        "exact": True,
    }


def graphic_degree_one_dimension_lower_bound() -> dict:
    """Return a certified lower bound for dim A^1 of the graphic matroid of Q6.

    The degree-one generators are indexed by nonempty proper flats. The
    connected-matroid linear relations have rank |E|-1 = 191. Only exact
    rank-one, rank-two, and rank-three flat strata are included, so the
    returned dimension bound is deliberately marked non-exact.
    """
    low = enumerate_graphic_flats(max_rank=2, max_flats_per_rank=20_000)
    if any(not row["exact"] for row in low):
        raise RuntimeError("low-rank flat enumeration unexpectedly truncated")
    rank_three = count_rank3_graphic_flats()
    if not rank_three["exact"]:
        raise RuntimeError("rank-three flat count is not certified exact")
    counts = {row["rank"]: row["count"] for row in low}
    counts[3] = rank_three["count"]
    known_flats = sum(counts[k] for k in (1, 2, 3))
    linear_relation_rank = 192 - 1
    return {
        "known_nonempty_proper_flats": known_flats,
        "linear_relation_rank": linear_relation_rank,
        "dimension_lower_bound": known_flats - linear_relation_rank,
        "exact": False,
        "included_ranks": [1, 2, 3],
    }


def main() -> None:
    for row in enumerate_graphic_flats():
        qualifier = "=" if row["exact"] else ">"
        print(f"rank {row['rank']}: count {qualifier} {row['count']}")
    rank_three = count_rank3_graphic_flats()
    print(f"rank 3 (exact block count): {rank_three['count']}")
    print(f"rank 3 by block type: {rank_three['by_block_type']}")


if __name__ == "__main__":
    main()
