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


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    assert len(alpha) == 21
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    # The dual CW structure is the Poincare dual cellulation of B7.
    counts = {"dual_vertices": 14, "dual_edges": 21, "dual_faces": 9}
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
        "status": "NUMERIC_DIAGNOSTIC_WITH_EXACT_CELL_COUNTS",
        "common_dual_cellulation": counts,
        "euler_characteristic": euler,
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
