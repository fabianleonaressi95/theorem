#!/usr/bin/env python3
"""Exact rational inertia certificates for the Q6 A/B degree-1 crossing.

Uses sparse symmetric 1x1-pivot LDL^T congruence elimination over FLINT rationals.
The sign count of the exact pivots is the inertia of K-mu*G.
"""
from __future__ import annotations
import heapq, json, time
from pathlib import Path
import sympy as sp
from flint import fmpq
import q6_freudenthal_ab_exact_audit as exact
import q6_freudenthal_ab_spectral_audit as spectral
from q6_freudenthal_ab_exact_crossing_endpoints import build_exact_pencil, EPS

# Rational thresholds strictly between the numerically observed first positive
# eigenvalues of A and B at each endpoint.
MU = {
    str(EPS[0]): sp.Rational(7047, 100000),       # 0.070470
    str(EPS[1]): sp.Rational(704601, 10000000),   # 0.0704601
}

def fq(x):
    x = sp.Rational(x)
    return fmpq(int(x.p), int(x.q))

def exact_sparse_ldlt_inertia(M):
    """Sparse symmetric elimination with dynamic minimum-degree 1x1 pivots."""
    n = M.rows
    A = {}
    adj = [set() for _ in range(n)]
    for (i, j), value in M.todok().items():
        if value:
            if i > j: continue
            q = fq(value)
            A[(i, j)] = q
            if i != j:
                adj[i].add(j); adj[j].add(i)
    active = set(range(n))
    heap = [(len(adj[i]), i) for i in range(n) if A.get((i, i), fmpq(0)) != 0]
    heapq.heapify(heap)
    signs = [0, 0, 0]
    pivot_abs_min = None
    steps = 0
    while active:
        while heap:
            deg, k = heapq.heappop(heap)
            if k in active and len(adj[k]) == deg and A.get((k, k), fmpq(0)) != 0:
                break
        else:
            raise ArithmeticError("No nonzero diagonal pivot remains; 2x2 pivot required")
        d = A[(k, k)]
        if d > 0: signs[0] += 1
        elif d < 0: signs[1] += 1
        else: signs[2] += 1
        ad = abs(d)
        if pivot_abs_min is None or ad < pivot_abs_min: pivot_abs_min = ad
        nbr = sorted(adj[k])
        vals = {i: A[(min(i,k), max(i,k))] for i in nbr}
        # Schur complement update on the current neighbor clique.
        for a, i in enumerate(nbr):
            vi = vals[i]
            for j in nbr[a:]:
                key = (i, j) if i <= j else (j, i)
                old = A.get(key, fmpq(0))
                new = old - vi * vals[j] / d
                if new:
                    A[key] = new
                    if i != j and j not in adj[i]:
                        adj[i].add(j); adj[j].add(i)
                        if i in active: heapq.heappush(heap, (len(adj[i]), i))
                        if j in active: heapq.heappush(heap, (len(adj[j]), j))
                elif key in A:
                    del A[key]
                    if i != j and j in adj[i]:
                        adj[i].remove(j); adj[j].remove(i)
                        if i in active: heapq.heappush(heap, (len(adj[i]), i))
                        if j in active: heapq.heappush(heap, (len(adj[j]), j))
        # Remove pivot row/column.
        for i in nbr:
            adj[i].discard(k)
            A.pop((min(i,k), max(i,k)), None)
            heapq.heappush(heap, (len(adj[i]), i))
        A.pop((k,k), None)
        adj[k].clear()
        active.remove(k)
        steps += 1
        if steps % 100 == 0:
            print(f"LDLT pivots {steps}/{n}; active_edges={sum(map(len,adj))//2}", flush=True)
    return {"positive": signs[0], "negative": signs[1], "zero": signs[2],
            "pivots": steps, "minimum_absolute_pivot": str(pivot_abs_min)}

def main():
    out = {
        "status": "EXACT_RATIONAL_INERTIA_CERTIFICATE",
        "method": "sparse symmetric congruence LDL^T with exact FLINT rational arithmetic and nonzero 1x1 pivots",
        "degree": 1,
        "mu_rational_by_epsilon": {k: str(v) for k,v in MU.items()},
        "configurations": {},
        "interpretation": {},
    }
    for label, vectors in (("A", exact.A), ("B", exact.B)):
        out["configurations"][label] = {}
        for eps in EPS:
            key = str(eps)
            print(f"BUILD {label} epsilon={key}", flush=True)
            G, K, dims, local_count = build_exact_pencil(vectors, eps)
            mu = MU[key]
            pencil = K - mu * G
            print(f"INERTIA {label} epsilon={key} mu={mu}", flush=True)
            inertia = exact_sparse_ldlt_inertia(pencil)
            assert inertia["positive"] + inertia["negative"] + inertia["zero"] == G.rows
            assert inertia["zero"] == 0
            out["configurations"][label][key] = {
                "mu": str(mu), "matrix_dimension": G.rows,
                "inertia": inertia,
                "exact_rational_entries": True,
                "symmetric_pencil": True,
                "local_gram_blocks_exactly_spd": local_count,
            }
            print(f"RESULT {label} {key} {json.dumps(inertia)}", flush=True)
    left, right = str(EPS[0]), str(EPS[1])
    aL=out["configurations"]["A"][left]["inertia"]
    bL=out["configurations"]["B"][left]["inertia"]
    aR=out["configurations"]["A"][right]["inertia"]
    bR=out["configurations"]["B"][right]["inertia"]
    assert (aL["negative"],bL["negative"]) == (7,6)
    assert (aR["negative"],bR["negative"]) == (6,7)
    out["interpretation"] = {
        "left_endpoint": "A has exactly one more positive generalized eigenvalue below mu than B",
        "right_endpoint": "B has exactly one more positive generalized eigenvalue below mu than A",
        "certified_conclusion": "The smallest positive generalized eigenvalues of A and B exchange order between the two rational epsilon endpoints; continuity implies at least one crossing in the open interval.",
        "crossing_uniqueness": "OPEN",
        "eigenvalue_branch_simple_everywhere": "OPEN",
    }
    out["status"] = "PASS_EXACT_ENDPOINT_INERTIA_AND_CROSSING_EXISTENCE"
    Path("audits/Q6_FREUDENTHAL_AB_EXACT_INERTIA.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(out,indent=2))

if __name__ == "__main__":
    main()
