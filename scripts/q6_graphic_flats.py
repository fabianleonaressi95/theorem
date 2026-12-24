"""Exact, cutoff-aware enumeration of low-rank flats of the Q6 graphic matroid.

The six-cube is represented by vertices 0..63; an edge joins v to v ^ (1 << i).
A graphic flat is determined by the connected-component partition of a spanning
subgraph: it contains every cube edge whose endpoints lie in the same block.
"""
from __future__ import annotations

from itertools import combinations
from functools import lru_cache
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
    """Test connectivity of the induced cube subgraph on a small vertex set."""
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


def _connected_vertex_subsets(size: int, adjacency: List[int]) -> set[int]:
    """Generate each connected induced vertex subset of a fixed size once."""
    if size < 1:
        return set()
    current = {1 << v for v in range(N_VERTICES)}
    for _ in range(1, size):
        following = set()
        for subset in current:
            boundary = 0
            pending = subset
            while pending:
                bit = pending & -pending
                pending -= bit
                vertex = bit.bit_length() - 1
                boundary |= adjacency[vertex]
            boundary &= ~subset
            while boundary:
                bit = boundary & -boundary
                boundary -= bit
                following.add(subset | bit)
        current = following
    return current


def _count_two_matchings(vertex_mask: int, adjacency: List[int]) -> int:
    """Count unordered pairs of vertex-disjoint edges induced by vertex_mask."""
    degrees = []
    edge_count_twice = 0
    pending = vertex_mask
    while pending:
        bit = pending & -pending
        pending -= bit
        vertex = bit.bit_length() - 1
        degree = (adjacency[vertex] & vertex_mask).bit_count()
        degrees.append(degree)
        edge_count_twice += degree
    edge_count = edge_count_twice // 2
    intersecting_pairs = sum(degree * (degree - 1) // 2 for degree in degrees)
    return edge_count * (edge_count - 1) // 2 - intersecting_pairs


def count_rank4_graphic_flats() -> dict:
    """Count rank-four flats by the exhaustive connected-block types.

    The types are 5, 4+2, 3+3, 3+2+2, and 2+2+2+2. Matching-pair counts
    use an exact degree formula rather than storing millions of matchings.
    """
    adjacency = _cube_adjacency_masks()
    all_vertices = (1 << N_VERTICES) - 1
    edges = [
        (1 << v) | (1 << (v ^ (1 << axis)))
        for v in range(N_VERTICES)
        for axis in range(N_AXES)
        if v < (v ^ (1 << axis))
    ]
    triples = sorted(_connected_vertex_subsets(3, adjacency))
    quadruples = _connected_vertex_subsets(4, adjacency)
    quintuples = _connected_vertex_subsets(5, adjacency)
    count_5 = len(quintuples)
    count_4_2 = sum(1 for block in quadruples for edge in edges if not (block & edge))
    count_3_3 = sum(
        1 for i, left in enumerate(triples)
        for right in triples[i + 1:] if not (left & right)
    )
    count_3_2_2 = sum(
        _count_two_matchings(all_vertices ^ triple, adjacency) for triple in triples
    )
    pair_sum = 0
    for i, left in enumerate(edges):
        for right in edges[i + 1:]:
            if not (left & right):
                pair_sum += _count_two_matchings(all_vertices ^ (left | right), adjacency)
    if pair_sum % 6:
        raise ArithmeticError("four-edge matching count failed divisibility by 6")
    count_2_2_2_2 = pair_sum // 6
    by_type = {
        "5": count_5,
        "4+2": count_4_2,
        "3+3": count_3_3,
        "3+2+2": count_3_2_2,
        "2+2+2+2": count_2_2_2_2,
    }
    return {"rank": 4, "by_block_type": by_type,
            "count": sum(by_type.values()), "exact": True}


def _count_three_matchings(vertex_mask: int, adjacency: List[int]) -> int:
    """Count 3-edge matchings in an induced subgraph of the triangle-free cube.

    Regard its edges as vertices of the line graph. Three pairwise-disjoint
    original edges are an independent triple in that line graph. Inclusion-
    exclusion over conflict edges gives
      C(m,3) - q(m-2) + sum_e C(deg_L(e),2) - triangles(L).
    Here q=sum_v C(deg_G(v),2), deg_L(uv)=deg_G(u)+deg_G(v)-2, and,
    because Q6 is triangle-free, triangles(L)=sum_v C(deg_G(v),3).
    """
    degrees = [0] * N_VERTICES
    pending = vertex_mask
    degree_sum = 0
    while pending:
        bit = pending & -pending
        pending -= bit
        vertex = bit.bit_length() - 1
        degree = (adjacency[vertex] & vertex_mask).bit_count()
        degrees[vertex] = degree
        degree_sum += degree
    edge_count = degree_sum // 2
    if edge_count < 3:
        return 0

    conflict_pairs = sum(degree * (degree - 1) // 2 for degree in degrees)
    conflict_wedges = 0
    pending = vertex_mask
    while pending:
        bit = pending & -pending
        pending -= bit
        vertex = bit.bit_length() - 1
        neighbors = adjacency[vertex] & vertex_mask
        while neighbors:
            other_bit = neighbors & -neighbors
            neighbors -= other_bit
            other = other_bit.bit_length() - 1
            if vertex < other:
                line_degree = degrees[vertex] + degrees[other] - 2
                conflict_wedges += line_degree * (line_degree - 1) // 2
    line_triangles = sum(
        degree * (degree - 1) * (degree - 2) // 6 for degree in degrees
    )
    count = (
        edge_count * (edge_count - 1) * (edge_count - 2) // 6
        - conflict_pairs * (edge_count - 2)
        + conflict_wedges
        - line_triangles
    )
    if count < 0:
        raise ArithmeticError("three-matching inclusion-exclusion became negative")
    return count


def count_rank5_graphic_flats() -> dict:
    """Count rank-five flats by all seven exhaustive connected-block types.

    Types: 6, 5+2, 4+3, 4+2+2, 3+3+2, 3+2+2+2, and 2+2+2+2+2.
    The last two use an exact triangle-free line-graph formula for 3-matchings.
    """
    adjacency = _cube_adjacency_masks()
    all_vertices = (1 << N_VERTICES) - 1
    edges = [
        (1 << vertex) | (1 << (vertex ^ (1 << axis)))
        for vertex in range(N_VERTICES)
        for axis in range(N_AXES)
        if vertex < (vertex ^ (1 << axis))
    ]
    triples = sorted(_connected_vertex_subsets(3, adjacency))
    quadruples = _connected_vertex_subsets(4, adjacency)
    quintuples = _connected_vertex_subsets(5, adjacency)
    six_sets = _connected_vertex_subsets(6, adjacency)

    count_6 = len(six_sets)
    count_5_2 = sum(
        1 for block in quintuples for edge in edges if not (block & edge)
    )
    count_4_3 = sum(
        1 for block in quadruples for triple in triples if not (block & triple)
    )
    count_4_2_2 = sum(
        _count_two_matchings(all_vertices ^ block, adjacency)
        for block in quadruples
    )

    count_3_3_2 = 0
    for index, left in enumerate(triples):
        for right in triples[index + 1:]:
            if left & right:
                continue
            available = all_vertices ^ (left | right)
            count_3_3_2 += sum(
                1 for edge in edges if (available & edge) == edge
            )

    count_3_2_2_2 = sum(
        _count_three_matchings(all_vertices ^ triple, adjacency)
        for triple in triples
    )

    pair_sum = 0
    for index, left in enumerate(edges):
        for right in edges[index + 1:]:
            if not (left & right):
                pair_sum += _count_three_matchings(
                    all_vertices ^ (left | right), adjacency
                )
    if pair_sum % 10:
        raise ArithmeticError("five-edge matching count failed divisibility by 10")
    count_2_2_2_2_2 = pair_sum // 10

    by_type = {
        "6": count_6,
        "5+2": count_5_2,
        "4+3": count_4_3,
        "4+2+2": count_4_2_2,
        "3+3+2": count_3_3_2,
        "3+2+2+2": count_3_2_2_2,
        "2+2+2+2+2": count_2_2_2_2_2,
    }
    return {
        "rank": 5,
        "by_block_type": by_type,
        "count": sum(by_type.values()),
        "exact": True,
    }


def _count_four_matchings(vertex_mask: int, adjacency: List[int],
                          edges: List[int]) -> int:
    """Count 4-edge matchings by summing complementary 2-matching counts."""
    pair_sum = 0
    available = [edge for edge in edges if (edge & vertex_mask) == edge]
    for index, left in enumerate(available):
        for right in available[index + 1:]:
            if left & right:
                continue
            pair_sum += _count_two_matchings(
                vertex_mask ^ (left | right), adjacency
            )
    if pair_sum % 6:
        raise ArithmeticError("four-matching count failed divisibility by 6")
    return pair_sum // 6


def _rank6_matching_certificate() -> dict:
    """Run two independent exact C++ recurrences for the six-matching count."""
    import shutil
    import subprocess
    import tempfile
    from pathlib import Path

    source = Path(__file__).with_name("q6_rank6_matching_certificate.cpp")
    compiler = shutil.which("c++") or shutil.which("g++")
    if compiler is None:
        raise RuntimeError("a C++17 compiler is required for the rank-six certificate")
    with tempfile.TemporaryDirectory(prefix="q6-rank6-") as directory:
        executable = str(Path(directory) / "q6_rank6_certificate")
        subprocess.run(
            [compiler, "-O3", "-std=c++17", str(source), "-o", executable],
            check=True, capture_output=True, text=True, timeout=120,
        )
        result = subprocess.run(
            [executable], check=True, capture_output=True, text=True, timeout=120,
        )
    fields = dict(line.split("=", 1) for line in result.stdout.splitlines())
    pair_count = int(fields["pair_recursion"])
    triple_count = int(fields["triple_recursion"])
    if pair_count != triple_count:
        raise ArithmeticError("independent six-matching recurrences disagree")
    triple_four_count = int(fields["triple_plus_four"])
    return {"six_matching": pair_count, "triple_plus_four": triple_four_count}


def _induced_edge_count(vertex_mask: int, adjacency: List[int]) -> int:
    degree_sum = 0
    pending = vertex_mask
    while pending:
        bit = pending & -pending
        pending -= bit
        vertex = bit.bit_length() - 1
        degree_sum += (adjacency[vertex] & vertex_mask).bit_count()
    return degree_sum // 2


@lru_cache(maxsize=1)
def count_rank6_graphic_flats() -> dict:
    """Count all eleven rank-six connected-block types exactly.

    The final 6-edge matching count is independently certified by two C++17
    recurrences; all other strata are counted by the Python connected-block
    and matching formulas.
    """
    adjacency = _cube_adjacency_masks()
    all_vertices = (1 << N_VERTICES) - 1
    edges = [
        (1 << vertex) | (1 << (vertex ^ (1 << axis)))
        for vertex in range(N_VERTICES)
        for axis in range(N_AXES)
        if vertex < (vertex ^ (1 << axis))
    ]
    triples = sorted(_connected_vertex_subsets(3, adjacency))
    quadruples = sorted(_connected_vertex_subsets(4, adjacency))
    quintuples = _connected_vertex_subsets(5, adjacency)
    six_sets = _connected_vertex_subsets(6, adjacency)
    seven_sets = _connected_vertex_subsets(7, adjacency)

    count_7 = len(seven_sets)
    count_6_2 = sum(
        156 + _induced_edge_count(block, adjacency) for block in six_sets
    )
    count_5_3 = sum(
        1 for block in quintuples for triple in triples if not (block & triple)
    )
    count_4_4 = sum(
        1 for index, left in enumerate(quadruples)
        for right in quadruples[index + 1:] if not (left & right)
    )
    count_5_2_2 = sum(
        _count_two_matchings(all_vertices ^ block, adjacency)
        for block in quintuples
    )
    count_4_3_2 = sum(
        150 + _induced_edge_count(block | triple, adjacency)
        for block in quadruples for triple in triples if not (block & triple)
    )
    count_4_2_2_2 = sum(
        _count_three_matchings(all_vertices ^ block, adjacency)
        for block in quadruples
    )

    triple_disjoint_masks = []
    for left in triples:
        compatible = 0
        for index, right in enumerate(triples):
            if not (left & right):
                compatible |= 1 << index
        triple_disjoint_masks.append(compatible)
    count_3_3_3_raw = 0
    count_3_3_2_2 = 0
    for index, left in enumerate(triples):
        for other_index in range(index + 1, len(triples)):
            right = triples[other_index]
            if left & right:
                continue
            remainder = all_vertices ^ (left | right)
            count_3_3_3_raw += (
                triple_disjoint_masks[index] & triple_disjoint_masks[other_index]
            ).bit_count()
            count_3_3_2_2 += _count_two_matchings(remainder, adjacency)
    if count_3_3_3_raw % 3:
        raise ArithmeticError("three-triple partition count failed divisibility by 3")
    count_3_3_3 = count_3_3_3_raw // 3

    matching_certificate = _rank6_matching_certificate()
    count_3_2_2_2_2 = matching_certificate["triple_plus_four"]
    count_2_2_2_2_2_2 = matching_certificate["six_matching"]

    by_type = {
        "7": count_7,
        "6+2": count_6_2,
        "5+3": count_5_3,
        "4+4": count_4_4,
        "5+2+2": count_5_2_2,
        "4+3+2": count_4_3_2,
        "4+2+2+2": count_4_2_2_2,
        "3+3+3": count_3_3_3,
        "3+3+2+2": count_3_3_2_2,
        "3+2+2+2+2": count_3_2_2_2_2,
        "2+2+2+2+2+2": count_2_2_2_2_2_2,
    }
    return {
        "rank": 6,
        "by_block_type": by_type,
        "count": sum(by_type.values()),
        "exact": True,
    }


def graphic_degree_one_dimension_lower_bound() -> dict:
    """Return a certified lower bound for dim A^1 of the graphic matroid of Q6.

    The degree-one generators are indexed by nonempty proper flats. The
    connected-matroid linear relations have rank |E|-1 = 191. Exact strata through rank six are included; the returned dimension bound
    remains a rigorous lower bound while graphic ranks seven through 62 remain open.
    """
    low = enumerate_graphic_flats(max_rank=2, max_flats_per_rank=20_000)
    if any(not row["exact"] for row in low):
        raise RuntimeError("low-rank flat enumeration unexpectedly truncated")
    rank_three = count_rank3_graphic_flats()
    rank_four = count_rank4_graphic_flats()
    rank_five = count_rank5_graphic_flats()
    rank_six = count_rank6_graphic_flats()
    if (not rank_three["exact"] or not rank_four["exact"]
            or not rank_five["exact"] or not rank_six["exact"]):
        raise RuntimeError("an included graphic flat stratum is not exactly counted")
    counts = {row["rank"]: row["count"] for row in low}
    counts[3] = rank_three["count"]
    counts[4] = rank_four["count"]
    counts[5] = rank_five["count"]
    counts[6] = rank_six["count"]
    known_flats = sum(counts[k] for k in (1, 2, 3, 4, 5, 6))
    linear_relation_rank = 192 - 1
    return {
        "known_nonempty_proper_flats": known_flats,
        "linear_relation_rank": linear_relation_rank,
        "dimension_lower_bound": known_flats - linear_relation_rank,
        "exact": False,
        "included_ranks": [1, 2, 3, 4, 5, 6],
        "rank_six_complete": True,
    }


def main() -> None:
    for row in enumerate_graphic_flats():
        qualifier = "=" if row["exact"] else ">"
        print(f"rank {row['rank']}: count {qualifier} {row['count']}")
    rank_three = count_rank3_graphic_flats()
    print(f"rank 3 (exact block count): {rank_three['count']}")
    print(f"rank 3 by block type: {rank_three['by_block_type']}")
    rank_four = count_rank4_graphic_flats()
    print(f"rank 4 (exact block count): {rank_four['count']}")
    print(f"rank 4 by block type: {rank_four['by_block_type']}")
    rank_five = count_rank5_graphic_flats()
    print(f"rank 5 (exact block count): {rank_five['count']}")
    print(f"rank 5 by block type: {rank_five['by_block_type']}")
    rank_six = count_rank6_graphic_flats()
    print(f"rank 6 (exact block count): {rank_six['count']}")
    print(f"rank 6 by block type: {rank_six['by_block_type']}")


if __name__ == "__main__":
    main()
