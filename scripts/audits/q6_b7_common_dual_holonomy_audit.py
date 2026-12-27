#!/usr/bin/env python3
"""Common dual-cell holonomy audit: Fano Fourier candidate versus BGTD.

The common base is the dual cellulation of the triangulated bipyramid B7:
14 dual vertices (primal triangles), 21 dual edges (primal edges), and
9 dual 2-cells (primal vertex stars).

A deliberately explicit candidate dualization of the Fano C7 transport is
used: on each dual edge crossing an equatorial primal edge put R(2*pi*k/7)
on E_k; on each dual edge crossing an apex spoke put I_2. This is a
well-defined SO(2) connection on the common dual 1-skeleton. It is not
silently identified with the original primal Fano connection.

The audit compares its nine dual-face holonomies with BGTD's nine
holonomies. Since SO(2) is abelian, the trace (2 cos angle) is gauge
invariant. This tests the stated candidate dualization, not every possible
dualization or every possible fibre identification.
"""
import json
import math
from fractions import Fraction
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def circular_distance(a, b):
    return abs(principal(a - b))


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [a[r][j] - q * a[rank][j] for j in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    assert len(alpha) == 21
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    # Build the actual dual CW incidence matrices. Dual vertices are
    # U_0..U_6,L_0..L_6; dual edges are e_i,a_i,b_i, oriented right->left.
    face_id = {f"U{i}": i for i in range(N)}
    face_id.update({f"L{i}": N + i for i in range(N)})
    edge_id = {f"e{i}": i for i in range(N)}
    edge_id.update({f"a{i}": N + i for i in range(N)})
    edge_id.update({f"b{i}": 2 * N + i for i in range(N)})
    dual_d1 = [[0] * (3 * N) for _ in range(2 * N)]
    for i in range(N):
        im1 = (i - 1) % N
        # e_i: L_i -> U_i; a_i: U_(i-1) -> U_i;
        # b_i: L_i -> L_(i-1).
        for tail, head, eid in (
            (face_id[f"L{i}"], face_id[f"U{i}"], edge_id[f"e{i}"]),
            (face_id[f"U{im1}"], face_id[f"U{i}"], edge_id[f"a{i}"]),
            (face_id[f"L{i}"], face_id[f"L{im1}"], edge_id[f"b{i}"]),
        ):
            dual_d1[tail][eid] -= 1
            dual_d1[head][eid] += 1

    dual_d2 = [[0] * (2 + N) for _ in range(3 * N)]
    # Apex dual faces: sum of seven upper/lower spokes.
    for i in range(N):
        dual_d2[edge_id[f"a{i}"]][0] = 1
        dual_d2[edge_id[f"b{i}"]][1] = 1
    # Equatorial dual face at v_i: a_i - e_i + b_i + e_(i-1).
    for i in range(N):
        im1 = (i - 1) % N
        dual_d2[edge_id[f"a{i}"]][2 + i] = 1
        dual_d2[edge_id[f"e{i}"]][2 + i] = -1
        dual_d2[edge_id[f"b{i}"]][2 + i] = 1
        dual_d2[edge_id[f"e{im1}"]][2 + i] += 1

    product = [
        [sum(dual_d1[r][k] * dual_d2[k][j] for k in range(3 * N))
         for j in range(2 + N)]
        for r in range(2 * N)
    ]
    assert all(x == 0 for row in product for x in row), "dual boundary squared != 0"
    rank_d1 = rank_q(dual_d1)
    rank_d2 = rank_q(dual_d2)
    betti = [
        2 * N - rank_d1,
        3 * N - rank_d1 - rank_d2,
        2 + N - rank_d2,
    ]
    assert (rank_d1, rank_d2, betti) == (13, 8, [1, 0, 1])

    # Exact flatness of the edgewise Fano candidate on the dual 2-cells:
    # each equatorial crossing has coefficient 1 (angle theta), spokes 0.
    # The integer cellular coboundary gives zero on every dual face.
    fano_edge_angle_coefficients = [1] * N + [0] * (2 * N)
    fano_face_angle_coefficients = [
        sum(dual_d2[edge][face] * fano_edge_angle_coefficients[edge]
            for edge in range(3 * N))
        for face in range(2 + N)
    ]
    assert fano_face_angle_coefficients == [0] * (2 + N)

    counts = {"dual_vertices": 2 * N, "dual_edges": 3 * N, "dual_faces": 2 + N}
    euler = counts["dual_vertices"] - counts["dual_edges"] + counts["dual_faces"]
    assert euler == 2

    # BGTD holonomies from the oriented dual face boundaries.
    bgtd = {"A": principal(sum(a)), "B": principal(sum(b))}
    for i in range(N):
        im1 = (i - 1) % N
        bgtd[f"v{i}"] = principal(a[i] - e[i] + b[i] + e[im1])

    # Explicit common-dual Fano candidate: E_k on equatorial crossings,
    # identity on both spoke families. Compute the same nine face products.
    sectors = {}
    for k in (1, 2, 3):
        theta = TAU * k / N
        fano = {"A": 0.0, "B": 0.0}
        for i in range(N):
            im1 = (i - 1) % N
            # At v_i: +a_i -e_i +b_i +e_(i-1).
            # Spokes contribute zero; equal equatorial angles cancel.
            fano[f"v{i}"] = principal(0.0 - theta + 0.0 + theta)
        distances = {
            name: circular_distance(fano[name], bgtd[name]) for name in bgtd
        }
        trace_diffs = {
            name: abs(2.0 * math.cos(fano[name]) - 2.0 * math.cos(bgtd[name]))
            for name in bgtd
        }
        sectors[f"E{k}"] = {
            "angle_radians": theta,
            "fano_dual_face_holonomies_radians": fano,
            "bgtd_dual_face_holonomies_radians": bgtd,
            "circular_distance_by_dual_face_radians": distances,
            "max_circular_distance_radians": max(distances.values()),
            "max_gauge_invariant_trace_difference": max(trace_diffs.values()),
            "fano_holonomy_traces": {name: 2.0 for name in fano},
            "bgtd_holonomy_traces": {
                name: 2.0 * math.cos(angle) for name, angle in bgtd.items()
            },
            "conclusion": (
                "MATCH_ON_DUAL_FACES"
                if max(trace_diffs.values()) < TOL
                else "NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION"
            ),
        }

    # Cyclic symmetry of BGTD vertex-star holonomy and distinct apex/equator classes.
    equatorial = [bgtd[f"v{i}"] for i in range(N)]
    cyclic_spread = max(circular_distance(x, equatorial[0]) for x in equatorial)
    assert cyclic_spread < 1e-7
    assert max(abs(bgtd[x]) for x in ("A", "B")) > TOL
    assert max(abs(x) for x in equatorial) > TOL
    assert all(v["conclusion"] == "NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION"
               for v in sectors.values())

    result = {
        "audit": "B7_COMMON_DUAL_CELL_FANO_BGTD_HOLONOMY",
        "status": "EXACT_DUAL_CELLULAR_CHAIN_CERTIFICATE / NUMERIC_HOLONOMY_DIAGNOSTIC",
        "common_dual_cellulation": counts,
        "euler_characteristic": euler,
        "dual_boundary_squared_zero": True,
        "dual_boundary_ranks_over_Q": {"rank_d1": rank_d1, "rank_d2": rank_d2},
        "dual_betti_numbers": betti,
        "fano_dual_face_angle_coefficients_over_Z": fano_face_angle_coefficients,
        "fano_candidate_flat_on_dual_2_cells_exactly": True,
        "bgtd_dual_face_holonomies_radians": bgtd,
        "bgtd_dual_face_holonomies_degrees": {
            name: angle * 180.0 / math.pi for name, angle in bgtd.items()
        },
        "bgtd_equatorial_cyclic_spread_radians": cyclic_spread,
        "fano_candidate_definition": (
            "on the common dual 1-skeleton, E_k rotation 2*pi*k/7 "
            "across equatorial primal edges and identity across apex spokes"
        ),
        "fourier_sector_comparisons": sectors,
        "logical_scope": (
            "Rules out gauge equivalence for the explicit edgewise dualization "
            "above, because SO(2) dual-face holonomy traces differ. It does not "
            "rule out other dualizations, base maps, or nontrivial intertwiners."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
