#!/usr/bin/env python3
"""Exact symbolic characteristic polynomials on the four T295 symmetry blocks.

Requires the optional dependency sympy (>=1.12).  All graph matrices and
symmetry-adapted bases are integral; the characteristic polynomials are
computed over Z[t, lambda].
"""
from __future__ import annotations

from itertools import product
import json
import sympy as sp

N = 64
STATES = list(product(range(8), repeat=2))
INDEX = {x: i for i, x in enumerate(STATES)}


def p3(x: int) -> int:
    return (x & 1) | ((x & 4) >> 1) | ((x & 2) << 1)


def graph_laplacian(edges: set[tuple[int, int]]) -> sp.Matrix:
    out = sp.zeros(N)
    for i, j in edges:
        out[i, i] += 1
        out[j, j] += 1
        out[i, j] -= 1
        out[j, i] -= 1
    return out


def symmetry_basis(e_s: int, e_g: int) -> list[sp.Matrix]:
    """Disjoint-support orbit sums for the (S,g) character (e_s,e_g)."""
    swap = [INDEX[(b, a)] for a, b in STATES]
    mirror = [INDEX[(p3(b), p3(a))] for a, b in STATES]
    perms = [list(range(N)), swap, mirror,
             [mirror[swap[i]] for i in range(N)]]
    signs = [1, e_s, e_g, e_s * e_g]
    seen: set[int] = set()
    columns = []
    for seed in range(N):
        if seed in seen:
            continue
        orbit = {perm[seed] for perm in perms}
        seen.update(orbit)
        vec = sp.zeros(N, 1)
        for perm, sign in zip(perms, signs):
            vec[perm[seed], 0] += sign
        if any(vec):
            columns.append(vec)
    return columns


def restricted_matrix(matrix: sp.Matrix, columns: list[sp.Matrix]) -> sp.Matrix:
    """Matrix of an invariant symmetric operator in an orthogonal orbit basis."""
    basis = sp.Matrix.hstack(*columns)
    norms = [(v.T * v)[0] for v in columns]
    gram_inverse = sp.diag(*[sp.Rational(1, n) for n in norms])
    return gram_inverse * basis.T * matrix * basis


def audit() -> dict:
    q_edges = set()
    for i, (a, b) in enumerate(STATES):
        for bit in range(3):
            for state in ((a ^ (1 << bit), b), (a, b ^ (1 << bit))):
                j = INDEX[state]
                if i < j:
                    q_edges.add((i, j))
    f_edges = {
        tuple(sorted((INDEX[(a, 0)], INDEX[(0, b)])))
        for a in range(1, 8) for b in range(1, 8)
        if (a & b).bit_count() % 2 == 0
    }
    lq, lf = graph_laplacian(q_edges), graph_laplacian(f_edges)
    t, lam = sp.symbols("t lambda")
    blocks = {}
    total_dimension = 0
    total_trace_q = 0
    total_trace_f = 0
    for e_s, e_g, label in [
        (1, 1, "S_plus_g_plus"),
        (1, -1, "S_plus_g_minus"),
        (-1, 1, "S_minus_g_plus"),
        (-1, -1, "S_minus_g_minus"),
    ]:
        columns = symmetry_basis(e_s, e_g)
        aq = restricted_matrix(lq, columns)
        af = restricted_matrix(lf, columns)
        dimension = len(columns)
        cp = sp.factor((aq + t * af).charpoly(lam).as_expr())
        blocks[label] = {
            "dimension": dimension,
            "characteristic_polynomial_factored": str(cp),
            "trace_LQ6": int(sp.trace(aq)),
            "trace_LFano": int(sp.trace(af)),
        }
        total_dimension += dimension
        total_trace_q += int(sp.trace(aq))
        total_trace_f += int(sp.trace(af))
    result = {
        "audit": "T295-JITTERBUG-FOUR-BLOCK-CHARPOLY",
        "operator": "H(t)=L_Q6+t*L_Fano, t=gamma0/theta",
        "coefficient_domain": "Z[t,lambda]",
        "blocks": blocks,
        "global_checks": {
            "dimension_sum": total_dimension,
            "trace_LQ6_sum": total_trace_q,
            "trace_LFano_sum": total_trace_f,
            "expected_dimension_sum": 64,
            "expected_trace_LQ6": 384,
            "expected_trace_LFano": 42,
        },
        "status": "EXACT_CERTIFICATE: symbolic characteristic polynomials computed from exact integer graph Laplacians.",
    }
    assert total_dimension == 64
    assert total_trace_q == 384
    assert total_trace_f == 42
    return result


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
