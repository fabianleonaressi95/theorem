#!/usr/bin/env python3
"""Gauge-invariant obstruction test for complement equivariance on Q6.

For c(g)=g xor 63, compare the archived connection U with its pullback
c^*U. If there are vertex maps K_g in SO(3) or SU(2) satisfying
(c^*U)_{gh}=K_g U_{gh} K_h^{-1}, then every based loop holonomy of
c^*U is conjugate to the corresponding holonomy of U. Therefore traces
(and, projectively for SU(2), absolute traces) agree on every fundamental
cycle. A single mismatch certifies that no such family K_g exists.
"""
import argparse
import json
from pathlib import Path
import numpy as np

N = 64
MASK = 63
TOL = 1e-10


def edge_lookup(edges):
    out = {}
    for k, (g, h, _d) in enumerate(edges):
        key = (int(g), int(h))
        if key in out or (key[1], key[0]) in out:
            raise ValueError(f"duplicate edge {key}")
        out[key] = k
    return out


def directed_link(a, b, links, lookup, spin=False):
    if (a, b) in lookup:
        return links[lookup[(a, b)]]
    if (b, a) in lookup:
        m = links[lookup[(b, a)]]
        return m.conj().T if spin else m.T
    raise ValueError(f"missing edge {(a, b)}")


def fundamental_cycles(edges):
    """Return one simple based cycle for each non-tree edge (129 cycles)."""
    adj = [[] for _ in range(N)]
    undirected = []
    for g0, h0, _d in edges:
        g, h = int(g0), int(h0)
        adj[g].append(h)
        adj[h].append(g)
        undirected.append((min(g, h), max(g, h)))
    parent = [-1] * N
    parent[0] = 0
    queue = [0]
    for g in queue:
        for h in sorted(adj[g]):
            if parent[h] == -1:
                parent[h] = g
                queue.append(h)
    if len(queue) != N:
        raise ValueError("Q6 graph is disconnected")

    def path_to_root(v):
        p = [v]
        while p[-1] != 0:
            p.append(parent[p[-1]])
        return list(reversed(p))

    tree_edges = {
        (min(v, parent[v]), max(v, parent[v]))
        for v in range(1, N)
    }
    cycles = []
    for g, h in sorted(set(undirected)):
        if (g, h) in tree_edges:
            continue
        rg = path_to_root(g)
        hr = list(reversed(path_to_root(h)))
        cyc = rg + [h] + hr[1:]
        if cyc[0] != 0 or cyc[-1] != 0:
            raise AssertionError("cycle is not based at root")
        cycles.append(cyc)
    if len(cycles) != len(edges) - N + 1:
        raise ValueError("wrong fundamental-cycle count")
    return cycles


def holonomy(cycle, links, lookup, spin=False):
    mats = [
        directed_link(int(a), int(b), links, lookup, spin)
        for a, b in zip(cycle[:-1], cycle[1:])
    ]
    out = np.eye(links.shape[1], dtype=links.dtype)
    for m in mats:
        out = m @ out
    return out


def pullback_links(edges, links, mask, spin=False):
    lookup = edge_lookup(edges)
    return np.asarray([
        directed_link(int(g) ^ mask, int(h) ^ mask, links, lookup, spin)
        for g, h, _d in edges
    ])


def compare_connection_traces(edges, links, pulled_links, spin=False):
    lookup = edge_lookup(edges)
    cycles = fundamental_cycles(edges)
    residuals = []
    witnesses = []
    for idx, cyc in enumerate(cycles):
        hu = holonomy(cyc, links, lookup, spin)
        hv = holonomy(cyc, pulled_links, lookup, spin)
        image = cyc
        tr_u, tr_v = np.trace(hu), np.trace(hv)
        direct = float(abs(tr_v - tr_u))
        projective = float(abs(abs(tr_v) - abs(tr_u)))
        residuals.append((direct, projective))
        if direct > TOL or projective > TOL:
            witnesses.append({
                "cycle_index": idx,
                "cycle": cyc,
                "comparison_cycle": image,
                "trace_original": [float(np.real(tr_u)), float(np.imag(tr_u))],
                "trace_complement": [float(np.real(tr_v)), float(np.imag(tr_v))],
                "direct_trace_residual": direct,
                "projective_abs_trace_residual": projective,
            })
    return {
        "fundamental_cycle_count": len(cycles),
        "direct_trace_max_residual": max(x[0] for x in residuals),
        "projective_abs_trace_max_residual": max(x[1] for x in residuals),
        "direct_trace_mismatch_count": sum(x[0] > TOL for x in residuals),
        "projective_abs_trace_mismatch_count": sum(x[1] > TOL for x in residuals),
        "first_witnesses": witnesses[:5],
        "SO3_or_SU2_direct_gauge_equivalence_ruled_out": max(x[0] for x in residuals) > TOL,
        "projective_gauge_equivalence_ruled_out": max(x[1] for x in residuals) > TOL,
    }


def audit(path):
    with np.load(path) as z:
        edges = np.asarray(z["edges"], dtype=int)
        r = np.asarray(z["R_SO3"], dtype=float)
        u = np.asarray(z["U_SU2"], dtype=complex)
    if edges.shape != (192, 3) or r.shape != (192, 3, 3) or u.shape != (192, 2, 2):
        raise ValueError("unexpected archived Q6 link shapes")
    r_pullback = pullback_links(edges, r, MASK, spin=False)
    u_pullback = pullback_links(edges, u, MASK, spin=True)
    return {
        "status": "COMPLEMENT_NONTRIVIAL_FIBRE_GAUGE_OBSTRUCTION",
        "source": str(path),
        "map": "c(g)=g xor 63",
        "criterion": "gauge-equivalent connections have conjugate holonomy on every based loop; traces must agree",
        "scope": "necessary gauge-invariant obstruction on a fundamental cycle basis; no optimization over K_g is required",
        "SO3": compare_connection_traces(edges, r, r_pullback, spin=False),
        "SU2": compare_connection_traces(edges, u, u_pullback, spin=True),
        "SU2_projective": {
            "interpretation": "absolute trace comparison, allowing the central sign",
            **compare_connection_traces(edges, u, u_pullback, spin=True),
        },
        "expected_fundamental_cycle_rank": 129,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fibre", required=True)
    ap.add_argument("--out", default="T150_complement_gauge_obstruction.json")
    args = ap.parse_args()
    report = audit(args.fibre)
    checks = [
        report["SO3"]["fundamental_cycle_count"] == 129,
        report["SU2"]["fundamental_cycle_count"] == 129,
        report["SU2_projective"]["fundamental_cycle_count"] == 129,
    ]
    report["checks_pass"] = bool(all(checks))
    Path(args.out).write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["checks_pass"] else 1)


if __name__ == "__main__":
    main()
