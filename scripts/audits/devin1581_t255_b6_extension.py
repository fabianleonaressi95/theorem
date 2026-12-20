#!/usr/bin/env python3
"""Issue #1581 / P4 audit: T255 twisted Hodge extension to B6 order complex.

The finite result is cohomological: H^1(B6;Z/2)=0, so every flat Z/2 sign
system is gauge-trivial.  Consequently the T117 -1 holonomy cannot be a flat
local system on B6, and there is no connected Möbius double cover of B6.
The untwisted order complex is the barycentric subdivision of the boundary
of a 5-simplex, hence has the S4 cohomology (1,0,0,0,1).
"""
from __future__ import annotations

import json
from pathlib import Path

from scripts.audits.q6_mobius_twisted_hodge_t255 import audit as t255_audit

N = 6
FULL = (1 << N) - 1
VERTICES = list(range(1, FULL))


def _subset(a: int, b: int) -> bool:
    return a != b and (a & b) == a


def _proper_nonempty_subsets(mask: int):
    sub = (mask - 1) & mask
    while sub:
        if sub:
            yield sub
        sub = (sub - 1) & mask


def b6_f_vector() -> list[int]:
    """f_k = number of (k+1)-vertex chains in the proper part of B6."""
    dp = {m: {1: 1} for m in VERTICES}
    for length in range(2, 6):
        for m in VERTICES:
            total = sum(dp[a].get(length - 1, 0) for a in _proper_nonempty_subsets(m))
            if total:
                dp[m][length] = total
    return [sum(dp[m].get(k + 1, 0) for m in VERTICES) for k in range(5)]


def _rank_gf2(rows) -> int:
    basis = {}
    for row in rows:
        x = row
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    return len(basis)


def h1_mod2() -> dict:
    vid = {m: i for i, m in enumerate(VERTICES)}
    edges = [(a, b) for a in VERTICES for b in VERTICES if a < b and _subset(a, b)]
    eid = {e: i for i, e in enumerate(edges)}
    triangles = [
        (a, b, c)
        for a in VERTICES
        for b in VERTICES
        if a < b and _subset(a, b)
        for c in VERTICES
        if b < c and _subset(b, c)
    ]
    d1 = [(1 << vid[a]) | (1 << vid[b]) for a, b in edges]
    d2 = []
    for a, b, c in triangles:
        mask = 0
        for e in ((a, b), (a, c), (b, c)):
            mask ^= 1 << eid[e]
        d2.append(mask)
    rank1, rank2 = _rank_gf2(d1), _rank_gf2(d2)
    return {
        "vertices": len(VERTICES),
        "edges": len(edges),
        "triangles": len(triangles),
        "rank_d1": rank1,
        "rank_d2": rank2,
        "H1_mod2": len(edges) - rank1 - rank2,
    }


def audit() -> dict:
    t255 = t255_audit()
    f_vector = b6_f_vector()
    h1 = h1_mod2()
    assert f_vector == [62, 540, 1560, 1800, 720]
    assert sum(f_vector[0::2]) - sum(f_vector[1::2]) == 2
    assert h1["H1_mod2"] == 0
    assert t255["twisted_cochain_complex"]["H0_dimension"] == 0
    assert t255["twisted_cochain_complex"]["H1_dimension"] == 0
    assert t255["cover"]["deck_sector_dimensions"] == {"even": 12, "odd": 12}

    return {
        "status": "EXACT_CERTIFICATE",
        "T255_cycle_certificate": {
            "base": "C12 with one -1 transport edge",
            "twisted_H0": t255["twisted_cochain_complex"]["H0_dimension"],
            "twisted_H1": t255["twisted_cochain_complex"]["H1_dimension"],
            "det_delta_0": t255["twisted_cochain_complex"]["det_delta_0"],
            "cover_deck_dimensions": t255["cover"]["deck_sector_dimensions"],
        },
        "B6_order_complex": {
            "f_vector": f_vector,
            "euler_characteristic": sum(f_vector[0::2]) - sum(f_vector[1::2]),
            "homotopy_type": "barycentric subdivision of boundary of Delta^5 = S^4",
            **h1,
            "ordinary_cohomology_dimensions": {"H0": 1, "H1": 0, "H2": 0, "H3": 0, "H4": 1},
        },
        "extension_theorem": {
            "statement": (
                "Every flat Z/2 sign local system on B6 is gauge-trivial because "
                "H^1(B6;Z/2)=0. Hence a twisted Z/2 cochain complex on B6 is "
                "gauge-equivalent to the untwisted one, and its cohomology is "
                "the ordinary S4 cohomology."
            ),
            "consequence_for_T117": (
                "The T117 -1 holonomy cannot be represented by a flat sign local "
                "system on B6; any discrete Möbius twist must keep curvature or "
                "restrict to a proper subcomplex."
            ),
            "deck_cover_consequence": (
                "There is no connected Möbius double cover of B6 from a flat "
                "Z/2 sign system; the 12+12 deck splitting of C24 does not "
                "extrapolate to B6."
            ),
        },
        "scope": {
            "proved": [
                "B6 f-vector and Euler characteristic",
                "H^1(B6;Z/2)=0 by exact GF(2) ranks",
                "flat Z/2 systems on B6 are gauge-trivial",
                "T255 cycle certificate remains exact on C12",
            ],
            "not_computed": [
                "full twisted Laplacian spectrum on all B6 cochain degrees",
                "mass-matrix or anisotropic Weitzenboeck operator",
                "continuum mobiuson/Kerr identification",
            ],
        },
    }


def main() -> None:
    result = json.dumps(audit(), indent=2, sort_keys=True)
    print(result)
    out = Path("reports/DEVIN1581_P4_T255_B6_EXTENSION.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(result + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
