#!/usr/bin/env python3
"""Modular rank witness and explicit quotient basis for the degree-three Q6 S6 reduction.

The matrix columns are theta_j*m, where m runs over the degree-two face-ring
monomials (squares and edges), and rows are degree-three face-ring monomials.
A nonzero modular pivot minor gives a rational lower bound on relation rank.
The Cohen--Macaulay Hilbert function gives the matching upper bound 57,519.
"""
import csv
from hashlib import sha256
import json
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audits.q6_ambient_s6_f_vector import ambient_s6_facets

PRIME = 1_000_003
N_VERTICES = 538
EXPECTED_RANK = 57_519
EXPECTED_QUOTIENT_DIMENSION = 16_427


def face_data():
    edges = set()
    triangles = set()
    for facet in ambient_s6_facets():
        edges.update(combinations(facet, 2))
        triangles.update(combinations(facet, 3))
    assert len(edges) == 9_288
    assert len(triangles) == 54_832
    adjacency = [set() for _ in range(N_VERTICES)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    return sorted(edges), sorted(triangles), adjacency


def degree_three_rows(edges, triangles, n_vertices=N_VERTICES):
    """Enumerate degree-three face-ring monomials for a supplied 1/2-skeleton."""
    rows = [(v, v, v) for v in range(n_vertices)]
    for u, v in edges:
        rows.extend(((u, u, v), (u, v, v)))
    rows.extend(triangles)
    rows.sort()
    assert len(rows) == n_vertices + 2 * len(edges) + len(triangles)
    assert len(set(rows)) == len(rows)
    return rows


def relation_support(monomial, adjacency):
    """Return the degree-three monomial rows supporting theta*m."""
    u, v = monomial
    if u == v:
        valid_w = [u, *sorted(adjacency[u])]
    else:
        valid_w = [u, v, *sorted(adjacency[u].intersection(adjacency[v]))]
    return [(w, tuple(sorted((u, v, w)))) for w in valid_w]


def relation_column(monomial, power, row_index, adjacency, prime=PRIME):
    column = {}
    for w, triple in relation_support(monomial, adjacency):
        row = row_index[triple]
        value = pow(w + 1, power, prime)
        if value:
            column[row] = (column.get(row, 0) + value) % prime
            if not column[row]:
                del column[row]
    return column


def minimum_degree_row_order(degree_two_monomials, rows, adjacency):
    """Order sparse rows by increasing input support degree to limit fill-in."""
    original_row_index = {monomial: i for i, monomial in enumerate(rows)}
    frequencies = [0] * len(rows)
    for monomial in degree_two_monomials:
        for _, triple in relation_support(monomial, adjacency):
            frequencies[original_row_index[triple]] += 7
    order = sorted(range(len(rows)), key=lambda row: (frequencies[row], row))
    return order, frequencies


def sparse_modular_elimination(edges, rows, adjacency):
    degree_two_monomials = [(v, v) for v in range(N_VERTICES)] + edges
    row_order, row_frequencies = minimum_degree_row_order(
        degree_two_monomials, rows, adjacency
    )
    row_rank = {original: rank for rank, original in enumerate(row_order)}
    original_row_index = {monomial: i for i, monomial in enumerate(rows)}
    row_index = {
        monomial: row_rank[original]
        for monomial, original in original_row_index.items()
    }
    pivots = {}
    pivot_columns = {}
    max_pivot_nnz = 0
    total_reductions = 0

    for monomial_index, monomial in enumerate(degree_two_monomials):
        for power in range(7):
            column_index = 7 * monomial_index + power
            column = relation_column(monomial, power, row_index, adjacency)
            while column:
                pivot = min(column)
                pivot_vector = pivots.get(pivot)
                if pivot_vector is None:
                    inverse = pow(column[pivot], PRIME - 2, PRIME)
                    normalized = {
                        row: value * inverse % PRIME
                        for row, value in column.items()
                        if value % PRIME
                    }
                    pivots[pivot] = normalized
                    pivot_columns[pivot] = column_index
                    max_pivot_nnz = max(max_pivot_nnz, len(normalized))
                    break
                factor = column[pivot]
                for row, value in pivot_vector.items():
                    updated = (column.get(row, 0) - factor * value) % PRIME
                    if updated:
                        column[row] = updated
                    elif row in column:
                        del column[row]
                total_reductions += 1

    # Convert the heuristic row order back to the frozen public monomial order.
    pairs = sorted(
        (row_order[rank], pivot_columns[rank]) for rank in pivot_columns
    )
    digest = sha256(
        ("\n".join(f"{row},{col}" for row, col in pairs) + "\n").encode()
    ).hexdigest()
    order_digest = sha256(
        ("\n".join(str(row) for row in row_order) + "\n").encode()
    ).hexdigest()
    return (
        len(pairs), digest, pairs, max_pivot_nnz, total_reductions,
        order_digest, max(row_frequencies, default=0),
    )


def write_basis(rows, pivot_pairs):
    pivot_rows = {row for row, _ in pivot_pairs}
    basis = [monomial for i, monomial in enumerate(rows) if i not in pivot_rows]
    if len(basis) != EXPECTED_QUOTIENT_DIMENSION:
        raise AssertionError(
            f"quotient complement has {len(basis)} rows, expected "
            f"{EXPECTED_QUOTIENT_DIMENSION}"
        )
    path = ROOT / "data" / "q6_s6_artinian_A3_basis.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["basis_index", "monomial_u", "monomial_v", "monomial_w"])
        for i, (u, v, w) in enumerate(basis):
            writer.writerow([i, u, v, w])
    payload = "".join(f"{u},{v},{w}\n" for u, v, w in basis)
    return len(basis), sha256(payload.encode()).hexdigest(), str(path.relative_to(ROOT))


def audit(export_basis=True):
    edges, triangles, adjacency = face_data()
    rows = degree_three_rows(edges, triangles)
    (
        rank, pivot_digest, pivot_pairs, max_nnz, reductions,
        row_order_digest, max_input_row_frequency,
    ) = sparse_modular_elimination(edges, rows, adjacency)
    report = {
        "status": "MODULAR_RANK_WITNESS",
        "degree": 3,
        "coefficient_field": "Q",
        "witness_field": f"F_{PRIME}",
        "degree_three_face_ring_rows": len(rows),
        "degree_two_monomials": N_VERTICES + len(edges),
        "parameter_relation_columns": 7 * (N_VERTICES + len(edges)),
        "modular_rank_lower_bound": rank,
        "pivot_pairs_sha256": pivot_digest,
        "max_normalized_pivot_nnz": max_nnz,
        "column_reductions": reductions,
        "row_order": "increasing initial support degree (stable original-row tie break)",
        "row_order_sha256": row_order_digest,
        "maximum_initial_row_frequency": max_input_row_frequency,
        "Cohen_Macaulay_Hilbert_upper_bound_for_relation_rank": len(rows) - EXPECTED_QUOTIENT_DIMENSION,
        "expected_relation_rank": EXPECTED_RANK,
        "quotient_dimension_from_h_vector": EXPECTED_QUOTIENT_DIMENSION,
        "basis_status": "NOT_EXPORTED",
    }
    if rank != EXPECTED_RANK:
        report["status"] = "RANK_WITNESS_INCOMPLETE"
        report["scope"] = (
            "The modular elimination did not reach the Hilbert upper bound; "
            "no rational rank equality or quotient basis is certified."
        )
        return report
    if export_basis:
        count, digest, path = write_basis(rows, pivot_pairs)
        report.update({
            "status": "EXACT_CERTIFICATE",
            "rational_parameter_relation_rank": rank,
            "rational_quotient_dimension": len(rows) - rank,
            "quotient_basis_status": "EXPORTED_NONPIVOT_MONOMIALS",
            "quotient_basis_count": count,
            "quotient_basis_sha256": digest,
            "quotient_basis_csv": path,
        })
    report["proof"] = (
        "The nonzero modular pivot minor gives rank_Q >= 57519. "
        "Cohen--Macaulayness and the certified l.s.o.p. give dim_Q A_3=16427, "
        "hence rank_Q <= 73946-16427=57519. Equality follows."
    )
    report["scope"] = (
        "Certifies the degree-three quotient basis and relation rank only. "
        "It does not compute multiplication matrices or a Lefschetz determinant."
    )
    return report


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    if result["status"] != "EXACT_CERTIFICATE":
        raise SystemExit("Q6 degree-three modular rank witness incomplete")
    print("Q6 AMBIENT S6 ARTINIAN DEGREE-3 MODULAR CERTIFICATE: PASS")
