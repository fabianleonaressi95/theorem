#!/usr/bin/env python3
"""Exact degree-2 Artinian reduction certificate for the ambient Q6 S6.

R=Q[Delta_6]/(theta_0,...,theta_6), using the explicit Vandermonde l.s.o.p.
The degree-2 face-ring basis consists of x_v^2 and x_u*x_v for edges.
The degree-2 parameter ideal is spanned by theta_j*x_v.

A rank-r minor nonzero modulo p is a nonzero integer minor, hence gives
rank_Q >= r. Since Delta_6 is a PL 6-sphere, its Stanley-Reisner ring is
Cohen-Macaulay; quotient by the l.s.o.p. has Hilbert function h(Delta_6).
Thus dim_Q R_2=h_2=6081 and the relation rank is at most 9826-6081=3745.
The modular rank 3745 therefore certifies the rational rank and quotient
dimension exactly.
"""
import csv
from hashlib import sha256
from itertools import combinations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.audits.q6_ambient_s6_f_vector import ambient_s6_facets

PRIME = 1_000_003


def edge_set():
    edges = set()
    for facet in ambient_s6_facets():
        edges.update(combinations(facet, 2))
    assert len(edges) == 9_288
    return edges


def modular_degree_two_rank():
    edges = edge_set()
    monomials = [(v, v) for v in range(538)] + sorted(edges)
    row_index = {monomial: i for i, monomial in enumerate(monomials)}
    adjacency = [[] for _ in range(538)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)

    pivots = {}
    pivot_columns = {}
    for v in range(538):
        support = [v] + sorted(adjacency[v])
        for j in range(7):
            column_index = 7 * v + j
            column = {
                row_index[tuple(sorted((v, w)))]: pow(w + 1, j, PRIME)
                for w in support
            }
            while column:
                pivot = min(column)
                if pivot not in pivots:
                    inverse = pow(column[pivot], PRIME - 2, PRIME)
                    pivots[pivot] = {
                        row: value * inverse % PRIME
                        for row, value in column.items() if value % PRIME
                    }
                    pivot_columns[pivot] = column_index
                    break
                factor = column[pivot]
                for row, value in pivots[pivot].items():
                    updated = (column.get(row, 0) - factor * value) % PRIME
                    if updated:
                        column[row] = updated
                    elif row in column:
                        del column[row]

    pairs = sorted((row, pivot_columns[row]) for row in pivot_columns)
    digest = sha256(
        ("\n".join(f"{row},{col}" for row, col in pairs) + "\n").encode()
    ).hexdigest()
    return len(pairs), digest, pairs, monomials


def audit():
    rank, digest, pairs, monomials = modular_degree_two_rank()
    assert rank == 3_745
    quotient_dimension = 9_826 - rank
    assert quotient_dimension == 6_081
    pivot_rows = {row for row, _ in pairs}
    quotient_basis = [monomials[i] for i in range(len(monomials)) if i not in pivot_rows]
    basis_payload = json.dumps(quotient_basis, separators=(",", ":")) + "\n"
    basis_digest = sha256(basis_payload.encode()).hexdigest()
    basis_csv_digest = sha256(
        ("\n".join(f"{u},{v}" for u, v in quotient_basis) + "\n").encode()
    ).hexdigest()
    assert len(quotient_basis) == quotient_dimension
    basis_path = ROOT / "data" / "q6_s6_artinian_A2_basis.csv"
    with basis_path.open(newline="", encoding="utf-8") as handle:
        basis_rows = list(csv.DictReader(handle))
    stored_basis = [
        (int(row["monomial_u"]), int(row["monomial_v"])) for row in basis_rows
    ]
    assert [int(row["basis_index"]) for row in basis_rows] == list(range(quotient_dimension))
    assert stored_basis == quotient_basis
    assert [
        row["monomial_type"] for row in basis_rows
    ] == ["square" if u == v else "edge" for u, v in quotient_basis]
    assert all(u != v for u, v in quotient_basis if u == v) is False
    return {
        "status": "EXACT_CERTIFICATE",
        "degree": 2,
        "coefficient_field": "Q",
        "modular_witness_field": f"F_{PRIME}",
        "degree_two_face_ring_basis_size": 9_826,
        "parameter_relation_columns": 7 * 538,
        "modular_rank_lower_bound": rank,
        "pivot_pairs_count": len(pairs),
        "pivot_pairs_sha256": digest,
        "quotient_basis_rule": "nonpivot degree-two monomial rows, in the frozen row order (all squares, then lexicographic edges)",
        "quotient_basis_count": len(quotient_basis),
        "quotient_basis_sha256": basis_digest,
        "quotient_basis_csv": "data/q6_s6_artinian_A2_basis.csv",
        "quotient_basis_csv_sha256": basis_csv_digest,
        "Cohen_Macaulay_Hilbert_upper_bound_for_quotient_dimension": 6_081,
        "rational_parameter_relation_rank": rank,
        "rational_quotient_dimension": quotient_dimension,
        "proof": (
            "The modular pivot minor is nonzero over F_p, hence the same "
            "integer minor is nonzero over Q and rank_Q>=3745. The PL-sphere "
            "Cohen-Macaulay Hilbert-series theorem gives dim_Q A_2=h_2=6081, "
            "so rank_Q<=9826-6081=3745. Equality follows."
        ),
        "scope": (
            "Certifies the degree-2 quotient dimension and relation rank. "
            "It exports a frozen monomial basis for A_2; multiplication matrices "
            "and bases in the other degrees are not computed, and no "
            "Lefschetz map is proved."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("Q6 AMBIENT S6 ARTINIAN DEGREE-2 AUDIT: PASS")
