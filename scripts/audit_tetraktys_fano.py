#!/usr/bin/env python3
"""Tetraktys -> Fano plane: decisive finite test.

Proposal: the 10 points of the Tetraktys (rows 1+2+3+4) might
generate, via a reference point + 7 others, the incidence
structure of the Fano plane PG(2,2), giving the chain
  Tetraktys -> 1+7 -> F_2^3 -> Fano -> GL(3,2)
and hence (1+7)x(1+7) = 1+7+7+49 for Q6.

Test: model the Tetraktys as the triangular lattice
T_4 = {(x,y) in Z^2 : x>=0, y>=0, x+y<=3}  (10 points, rows
of sizes 1,2,3,4).  Enumerate ALL collinear triples in the
lattice (3 directions).  Then, for EVERY 7-subset S of the
10 points, check whether the collinear triples inside S form
a Fano plane:
    - exactly 7 triples
    - every pair of S in exactly one triple
    - every point of S on exactly 3 triples
If no 7-subset works, the Tetraktys lattice does NOT contain
a Fano configuration -> the proposed chain fails at step 1.
(120 subsets: exhaustive, not sampled.)

Also reports:
- the full line spectrum of T_4 (sizes per direction)
- whether ANY subset size k yields a partial Fano (max score)
- status notes for Zeckendorf / Zernike / Leibniz links.
"""
import itertools
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "audits" / "TETRAKTYS_FANO.json"

# triangular lattice T_4: rows of 1,2,3,4 points
PTS = [(x, y) for x in range(4) for y in range(4 - x)]
assert len(PTS) == 10


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def collinear(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - \
           (b[1] - a[1]) * (c[0] - a[0]) == 0


# all maximal collinear subsets (lines) of T_4
def all_lines():
    lines = set()
    for a, b in itertools.combinations(PTS, 2):
        d = sub(b, a)
        # extend in both directions while staying in T_4
        line = set()
        for t in range(-5, 6):
            p = (a[0] + t * d[0], a[1] + t * d[1])
            # normalize direction to primitive step
            pass
        # primitive direction
        import math
        g = math.gcd(abs(d[0]), abs(d[1])) or 1
        step = (d[0] // g, d[1] // g)
        # find all lattice points on this line inside T_4
        # line through a with direction step: points a + t*step
        # plus possibly offset; since a,b on it, parametrize by t
        ts = []
        # solve membership: a + t*step in PTS for integer t
        # t range bounded by coords
        for t in range(-6, 7):
            p = (a[0] + t * step[0], a[1] + t * step[1])
            if p in PTS:
                ts.append(t)
        # also points on the same geometric line but reached via
        # the OTHER primitive direction sign are covered since
        # step may point either way; ensure we get the full set
        # by also scanning from b
        line = frozenset((a[0] + t * step[0],
                          a[1] + t * step[1]) for t in ts)
        if len(line) >= 2:
            lines.add(line)
    # dedupe: same geometric line may arise twice (from a,b and
    # from another pair) -- frozenset handles it
    return sorted(lines, key=lambda L: (len(L), sorted(L)))


LINES = all_lines()
line_spectrum = {}
for L in LINES:
    line_spectrum[len(L)] = line_spectrum.get(len(L), 0) + 1

# all collinear triples (3-subsets lying on some lattice line)
TRIPLES = set()
for L in LINES:
    for tri in itertools.combinations(sorted(L), 3):
        TRIPLES.add(tri)
TRIPLES = sorted(TRIPLES)


def is_fano(S, triples_in_S):
    """Check Fano axioms on subset S with its collinear triples."""
    Sset = set(S)
    # every pair in exactly one triple
    for a, b in itertools.combinations(S, 2):
        cnt = sum(1 for t in triples_in_S
                  if a in t and b in t)
        if cnt != 1:
            return False
    # each point on exactly 3 triples
    for p in S:
        if sum(1 for t in triples_in_S if p in t) != 3:
            return False
    return len(triples_in_S) == 7


# exhaustive search over 7-subsets
results = {"tested_7subsets": 0, "fano_found": [], "best_score": 0,
           "best_subset": None}
for S in itertools.combinations(PTS, 7):
    Sset = set(S)
    tris = [t for t in TRIPLES if set(t) <= Sset]
    results["tested_7subsets"] += 1
    # score: number of pairs covered exactly once + triple count
    score = len(tris)
    if score > results["best_score"]:
        results["best_score"] = score
        results["best_subset"] = {"S": [list(p) for p in S],
                                  "triples": [list(t) for t in tris]}
    if is_fano(S, tris):
        results["fano_found"].append({"S": [list(p) for p in S],
                                      "triples": [list(t)
                                                  for t in tris]})

# also: does ANY subset of any size k give a Fano plane?
fano_any_size = []
for k in range(7, 11):
    for S in itertools.combinations(PTS, k):
        Sset = set(S)
        tris = [t for t in TRIPLES if set(t) <= Sset]
        if is_fano(S, tris):
            fano_any_size.append({"k": k, "S": [list(p) for p in S]})

res = {
    "tetraktys_model": "T_4 triangular lattice, 10 points",
    "line_spectrum": line_spectrum,
    "num_distinct_lines": len(LINES),
    "num_collinear_triples": len(TRIPLES),
    "exhaustive_7subsets": results["tested_7subsets"],
    "fano_7subsets_found": len(results["fano_found"]),
    "fano_examples": results["fano_found"][:3],
    "best_7subset_score": results["best_score"],
    "best_7subset": results["best_subset"],
    "fano_any_subset_size": fano_any_size,
    "verdict": ("NO 7-subset of the Tetraktys lattice realizes "
                "the Fano plane under lattice collinearity"
                if not results["fano_found"] and not fano_any_size
                else "Fano configuration FOUND"),
    "downstream_status": {
        "zeckendorf": "coding layer, independent of the geometry; "
                      "needs an explicit state->integer map",
        "zernike": "optical mode basis; PR #1346 showed 7 modes "
                   "is not a natural truncation",
        "leibniz": "d(ab)=a db + b da IS the product rule "
                   "underlying the tensor decomposition "
                   "C[T]^2 = (2*1+V6) (x) (2*1+V6): the 49 mixed "
                   "sector is literally the Leibniz cross-term "
                   "structure -- this link survives independent "
                   "of the Tetraktys",
    },
}
OUT.write_text(json.dumps(res, indent=2, default=str))
print(json.dumps(res, indent=2, default=str))
