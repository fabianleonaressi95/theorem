#!/usr/bin/env python3
"""Exact Aut(Q6)-orbit decomposition of all graphic-matroid flats of ranks 0-2.

A flat of a graphic matroid is encoded by the non-singleton vertex blocks of
its component partition. Its rank is sum_B (|B|-1). For Q6, rank-two flats
have type [3] or [2,2]. The 21 coordinate flips and adjacent coordinate
transpositions generate C2^6 semidirect S6; BFS under these generators gives
complete orbits, not just sampled orbit sizes.
"""
from collections import deque
from itertools import combinations
import json
from pathlib import Path

N = 6
V = range(1 << N)


def act(v, perm, flips):
    out = 0
    for i in range(N):
        out |= (((v >> i) & 1) ^ flips[i]) << perm[i]
    return out


def canon(blocks):
    return tuple(sorted(tuple(sorted(b)) for b in blocks))


def image(flat, perm, flips):
    return canon(tuple(tuple(act(v, perm, flips) for v in b) for b in flat))


def connected(block):
    s = set(block)
    seen = {next(iter(s))}
    todo = list(seen)
    while todo:
        v = todo.pop()
        for i in range(N):
            w = v ^ (1 << i)
            if w in s and w not in seen:
                seen.add(w)
                todo.append(w)
    return len(seen) == len(s)


def connected_blocks(size):
    return [tuple(c) for c in combinations(V, size) if connected(c)]


def rank_two_flats():
    edges = [tuple(c) for c in combinations(V, 2) if connected(c)]
    triples = connected_blocks(3)
    flats = {canon((b,)) for b in triples}
    for i, a in enumerate(edges):
        A = set(a)
        for b in edges[i + 1:]:
            if A.isdisjoint(b):
                flats.add(canon((a, b)))
    return flats


def generators():
    ident = tuple(range(N))
    zero = (0,) * N
    for i in range(N):
        f = [0] * N
        f[i] = 1
        yield (ident, tuple(f))
    for i in range(N - 1):
        p = list(ident)
        p[i], p[i + 1] = p[i + 1], p[i]
        yield (tuple(p), zero)


def orbit_decomposition(universe):
    gens = tuple(generators())
    unseen = set(universe)
    records = []
    while unseen:
        seed = min(unseen)
        orbit = {seed}
        queue = deque([seed])
        unseen.remove(seed)
        while queue:
            x = queue.popleft()
            for p, f in gens:
                y = image(x, p, f)
                if y not in orbit:
                    assert y in universe, "group action left the flat universe"
                    orbit.add(y)
                    unseen.discard(y)
                    queue.append(y)
        records.append({
            "representative": [list(b) for b in seed],
            "orbit_size": len(orbit),
            "stabilizer_order": 46080 // len(orbit)
        })
    return sorted(records, key=lambda x: (x["orbit_size"], x["representative"]))


def main():
    flats = rank_two_flats()
    assert len(flats) == 18336
    rank1 = [canon((tuple(c),)) for c in combinations(V, 2) if connected(c)]
    assert len(rank1) == 192
    orbits1 = orbit_decomposition(set(rank1))
    orbits2 = orbit_decomposition(flats)
    assert sum(o["orbit_size"] for o in orbits1) == 192
    assert sum(o["orbit_size"] for o in orbits2) == 18336
    assert len(orbits1) == 1
    result = {
        "group": "Aut(Q6)=C2^6 semidirect S6",
        "group_order": 46080,
        "encoding": "non-singleton connected blocks of the vertex component partition",
        "rank_1": {"flat_count": 192, "orbit_count": len(orbits1), "orbits": orbits1},
        "rank_2": {"flat_count": len(flats), "orbit_count": len(orbits2), "orbits": orbits2},
        "method": "complete BFS under six coordinate flips and five adjacent coordinate swaps",
        "status": {
            "rank_1_orbits": "EXACT_CERTIFICATE",
            "rank_2_orbits": "EXACT_CERTIFICATE",
            "rank_3_and_higher_orbits": "OPEN",
            "full_chow_representation": "OPEN",
            "lefschetz_blocks": "OPEN"
        }
    }
    Path("q6_low_rank_flat_orbits.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
