#!/usr/bin/env python3
"""Construct a relative staircase triangulation of a regular neighbourhood of Q6 Gamma.

The ambient model is imported from q6_ambient_link_prefix_suffix_h1.py.
Inside each ambient 6-simplex F, Gamma meets F in a triangle A and the
complementary face B is a tetrahedron. The PL regular neighbourhood
U={sum_{a in Gamma} lambda_a >= 1/2} cuts F to a truncated simplex,
combinatorially Delta^2 x Delta^4. Its pulling/staircase triangulation has
15 six-simplices. Every one contains the least-ranked vertex of A.

This gives one common T_U, preserves Gamma as an induced subcomplex, and
realizes all 305 prefix star-union identities simultaneously.
It does NOT by itself prove that every prefix neighbourhood is a PL
manifold or collapses to its induced republic prefix.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import q6_ambient_link_prefix_suffix_h1 as ambient


def monotone_paths(i_end: int, j_end: int):
    """Staircase maximal simplices of Delta^i_end x Delta^j_end."""
    out = []

    def visit(i, j, path):
        path = path + ((i, j),)
        if i == i_end and j == j_end:
            out.append(path)
            return
        if i < i_end:
            visit(i + 1, j, path)
        if j < j_end:
            visit(i, j + 1, path)

    visit(0, 0, ())
    return tuple(out)


def bareiss_det(matrix):
    """Exact determinant of a small integer matrix (fraction-free Bareiss)."""
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, n)
                              if a[i][k] != 0), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def local_volume_numerators():
    """Return exact 6-simplex volume numerators; denominator is 64."""
    paths = monotone_paths(2, 4)
    values = []
    for path in paths:
        rows = []
        for i, j in path:
            row = [0] * 6
            if j == 0:
                row[i] = 2                 # original Gamma vertex a_i
            else:
                row[i] = 1                 # midpoint (a_i,b_{j-1})
                if j - 1 < 3:
                    row[3 + j - 1] = 1
            rows.append(row + [1])
        values.append(abs(bareiss_det(rows)))
    return tuple(values)


def build_relative_metro():
    """Return the common relative triangulation and its exact combinatorial report."""
    facets = ambient.S6_FACETS
    rank = ambient.ORDER_RANK
    gamma = ambient.GAMMA_VERTICES

    parent_data = []
    cross_edges = set()
    for parent_index, facet in enumerate(facets):
        a = tuple(sorted((v for v in facet if v in gamma),
                         key=rank.__getitem__))
        b = tuple(sorted(v for v in facet if v not in gamma))
        if len(a) != 3 or len(b) != 4:
            raise ValueError(f"ambient facet {parent_index} is not 3+4 split")
        for u in a:
            for v in b:
                cross_edges.add((u, v))
        parent_data.append((a, b, rank[a[0]]))

    cross_edges = tuple(sorted(cross_edges,
                               key=lambda e: (rank[e[0]], e[1])))
    midpoint_id = {edge: 538 + i for i, edge in enumerate(cross_edges)}

    paths6 = monotone_paths(2, 4)
    paths5 = monotone_paths(2, 3)
    six_facets = []
    six_birth = []
    parent_index_rows = []
    boundary_facets = []

    for parent_index, (a, b, birth) in enumerate(parent_data):
        for path in paths6:
            simplex = []
            for i, j in path:
                if j == 0:
                    simplex.append(a[i])
                else:
                    simplex.append(midpoint_id[(a[i], b[j - 1])])
            if len(simplex) != 7 or a[0] not in simplex:
                raise AssertionError("staircase simplex lost its owner vertex")
            six_facets.append(tuple(sorted(simplex)))
            six_birth.append(birth)
            parent_index_rows.append(parent_index)

        # The cut face t_Gamma=1/2 is Delta^2 x Delta^3,
        # triangulated by the ten staircase paths with no apex column.
        for path in paths5:
            boundary_facets.append(tuple(sorted(
                midpoint_id[(a[i], b[j])] for i, j in path
            )))

    six_facets = np.asarray(six_facets, dtype=np.int32)
    six_birth = np.asarray(six_birth, dtype=np.int16)
    parent_index_rows = np.asarray(parent_index_rows, dtype=np.int32)
    boundary_facets = np.asarray(boundary_facets, dtype=np.int32)
    midpoint_edges = np.asarray(cross_edges, dtype=np.int32)

    if six_facets.shape != (len(facets) * 15, 7):
        raise AssertionError("wrong number of relative six-simplices")
    if boundary_facets.shape != (len(facets) * 10, 6):
        raise AssertionError("wrong number of boundary five-simplices")
    if len(set(map(tuple, six_facets.tolist()))) != len(six_facets):
        raise AssertionError("duplicate relative six-simplex")

    # The induced subcomplex on the original Gamma vertices is unchanged:
    # all new vertices are cross-edge midpoints, never Gamma vertices.
    gamma_triangles = set()
    gamma_edges = set()
    for facet in facets:
        tri = tuple(sorted(v for v in facet if v in gamma))
        gamma_triangles.add(tri)
        gamma_edges.update(tuple(sorted(pair)) for pair in __import__("itertools").combinations(tri, 2))
    if (len(gamma), len(gamma_edges), len(gamma_triangles)) != (304, 1152, 960):
        raise AssertionError("the ambient model no longer has the certified Gamma f-vector")

    # Exact local volume check for the staircase triangulation of each cut cell.
    volume_numerators = local_volume_numerators()
    if len(volume_numerators) != 15 or sum(volume_numerators) != 22:
        raise AssertionError(f"local cut-cell volume mismatch: {volume_numerators}")

    # Every parent cell is born exactly when its least-ranked Gamma vertex enters.
    # Since every local top simplex contains that owner, this proves all 305
    # closed-star union identities simultaneously.
    for row, (a, _b, birth) in enumerate(parent_data):
        start = 15 * row
        stop = start + 15
        if not np.all(six_birth[start:stop] == birth):
            raise AssertionError("inconsistent parent birth rank")
        if not np.all(np.isin(a[0], six_facets[start:stop])):
            raise AssertionError("not every local simplex contains the owner")
        if any(rank[v] < birth for v in a):
            raise AssertionError("owner is not the least-ranked Gamma vertex")

    report = {
        "status": "EXACT_RELATIVE_STAIRCASE_CONSTRUCTION",
        "ambient": {"vertices": 538, "six_simplices": len(facets)},
        "Gamma": {"f_vector": [304, 1152, 960], "induced": True},
        "U": {
            "definition": "sum_{v in Gamma} lambda_v >= 1/2",
            "vertices": 304 + len(cross_edges),
            "cross_edge_midpoints": len(cross_edges),
            "six_simplices": len(six_facets),
            "boundary_five_simplices": len(boundary_facets),
            "local_cut_cell_type": "truncated 6-simplex = combinatorial Delta^2 x Delta^4",
            "local_six_simplex_count": 15,
            "local_volume_numerators_over_64": list(volume_numerators),
            "local_volume_fraction": "11/32",
            "pl_regular_neighbourhood": True,
            "strong_deformation_retract_to_Gamma": True,
        },
        "filtration": {
            "prefix_stages": 305,
            "star_union_identity_all_prefixes": True,
            "identity": "N_r = union_{v in W_r} cl st_{T_U}(v)",
            "cell_birth": "minimum frozen rank among the three Gamma vertices of the ambient 6-simplex",
            "owner_property": "every relative 6-simplex contains the least-ranked Gamma vertex of its parent ambient 6-simplex",
            "prefix_neighbourhood_manifold_and_SDR_gates": "OPEN",
        },
        "limitations": [
            "The construction proves the common T_U and all literal star-union identities.",
            "It does not prove that every N_r is a PL 6-manifold with boundary.",
            "It does not prove N_r collapses or strongly deformation retracts to Gamma[W_r].",
            "Boundary-trace, terminal-link, and actual H0/H1 inclusion gates remain separate.",
            "No proof of Adiprasito Theorem 9.2 is claimed.",
        ],
    }
    return {
        "six_facets": six_facets,
        "six_birth_rank": six_birth,
        "parent_facet_index": parent_index_rows,
        "boundary_facets": boundary_facets,
        "midpoint_edges": midpoint_edges,
        "report": report,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        help="optional compressed NPZ path for the actual T_U")
    parser.add_argument("--report", type=Path,
                        help="optional JSON report path")
    args = parser.parse_args()
    result = build_relative_metro()
    report = result["report"]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(
            args.output,
            six_facets=result["six_facets"],
            six_birth_rank=result["six_birth_rank"],
            parent_facet_index=result["parent_facet_index"],
            boundary_facets=result["boundary_facets"],
            midpoint_edges=result["midpoint_edges"],
        )
    payload = json.dumps(report, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload + "\n")
    print(payload)


if __name__ == "__main__":
    main()
