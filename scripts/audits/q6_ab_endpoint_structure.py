#!/usr/bin/env python3
"""Structural audit of the four *actual* Q6 A/B endpoint pencils.

No synthetic matrices or principal submatrix surrogates are used.  The report
records exact sparsity and connected-component structure after assembling
K(epsilon)-mu*G1 over QQ from the repository's Freudenthal/sheaf data.
"""
from __future__ import annotations
import json
from collections import Counter, deque
from pathlib import Path
import sympy as sp
import q6_freudenthal_ab_exact_audit as geometry
import q6_freudenthal_ab_exact_inertia as endpoint


def components_from_matrix(M):
    n = M.rows
    adj = [set() for _ in range(n)]
    for (i, j), value in M.todok().items():
        if value and i != j:
            adj[i].add(j)
            adj[j].add(i)
    seen = set()
    sizes = []
    for root in range(n):
        if root in seen:
            continue
        seen.add(root)
        todo = [root]
        size = 0
        while todo:
            u = todo.pop()
            size += 1
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        sizes.append(size)
    return sorted(sizes, reverse=True), adj


def bandwidth(adj):
    # Original canonical cochain ordering; no fill-reducing permutation.
    return max((abs(i-j) for i, nbrs in enumerate(adj) for j in nbrs), default=0)


def summarize(label, vectors, eps, mu):
    print(f"ASSEMBLING {label} eps={eps} mu={mu}", flush=True)
    M, dimension = endpoint.build_pencil(vectors, eps, mu)
    assert M.rows == M.cols == dimension
    entries = M.todok()
    asym = [(i,j) for (i,j),v in entries.items()
            if M[j,i] != v]
    if asym:
        raise AssertionError(f"{label}: matrix not exactly symmetric; first={asym[0]}")
    row_nnz = [0] * dimension
    diag_nnz = 0
    for (i,j), value in entries.items():
        if value:
            row_nnz[i] += 1
            if i == j:
                diag_nnz += 1
    comp_sizes, adj = components_from_matrix(M)
    degrees = [len(x) for x in adj]
    upper_nnz = sum(1 for (i,j),v in entries.items() if i < j and v)
    return {
        "label": label,
        "epsilon": str(eps),
        "mu": str(mu),
        "dimension": dimension,
        "nnz_full": len(entries),
        "nnz_diagonal": diag_nnz,
        "nnz_strict_upper": upper_nnz,
        "exactly_symmetric": True,
        "graph_components": len(comp_sizes),
        "component_sizes_desc": comp_sizes,
        "isolated_vertices": sum(d == 0 for d in degrees),
        "graph_degree_min": min(degrees, default=0),
        "graph_degree_max": max(degrees, default=0),
        "graph_degree_mean": (sum(degrees)/dimension if dimension else 0),
        "graph_degree_histogram": {str(k):v for k,v in sorted(Counter(degrees).items())},
        "row_nnz_min": min(row_nnz, default=0),
        "row_nnz_max": max(row_nnz, default=0),
        "row_nnz_histogram": {str(k):v for k,v in sorted(Counter(row_nnz).items())},
        "canonical_order_bandwidth": bandwidth(adj),
        "interpretation": (
            "Connected components are exact invariant coordinate blocks of this "
            "matrix. A single component means no direct block-diagonal split in "
            "the current canonical cochain basis; it does not rule out symmetry "
            "or representation-theoretic invariant subspaces."
        ),
    }


def main():
    cases = [
        ("A_left", geometry.A, endpoint.EPS[0], endpoint.MU[0]),
        ("A_right", geometry.A, endpoint.EPS[1], endpoint.MU[1]),
        ("B_left", geometry.B, endpoint.EPS[0], endpoint.MU[0]),
        ("B_right", geometry.B, endpoint.EPS[1], endpoint.MU[1]),
    ]
    reports = [summarize(*case) for case in cases]
    # The geometry A/B has different cochain dimensions; do not silently
    # compare their matrix indices. Compare only invariant scalar diagnostics.
    out = {
        "status": "EXACT_STRUCTURAL_AUDIT",
        "source": "scripts/audits/q6_freudenthal_ab_exact_audit.py",
        "matrix_definition": "K=G1*D0*G0^{-1}*D0.T*G1 + D1.T*G2*D1; M=K-mu*G1",
        "coefficient_field": "Q",
        "cases": reports,
        "scope": (
            "This is an audit of the four complete endpoint matrices, not an "
            "inertia certificate. It reports exact sparsity graph structure "
            "needed to choose a mathematically justified reduction."
        ),
    }
    Path("audits").mkdir(exist_ok=True)
    Path("audits/Q6_AB_ENDPOINT_STRUCTURAL_AUDIT.json").write_text(
        json.dumps(out, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(out, indent=2), flush=True)


if __name__ == "__main__":
    main()
