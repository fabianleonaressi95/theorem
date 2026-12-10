#!/usr/bin/env python3
"""Exact degree-2 Artinian reduction certificate for the ambient Q6 S6.

Let R=Q[Delta_6]/(theta_0,...,theta_6), with the explicit Vandermonde
l.s.o.p. committed in data/q6_s6_lsop_vandermonde_7x538.csv.
The degree-2 vector space of Q[Delta_6] has basis x_v^2 and x_u*x_v
for edges {u,v}.  The degree-2 part of the parameter ideal is spanned by
theta_j*x_v (0<=j<=6, 0<=v<538).

We compute the rank of this integer relation matrix modulo p=1,000,003.
A rank-r minor nonzero modulo p is a nonzero integer minor, hence gives
rank_Q >= r.  Since Delta_6 is a PL 6-sphere, its Stanley-Reisner ring
is Cohen-Macaulay; quotient by the certified l.s.o.p. has Hilbert function
h(Delta_6), so dim_Q R_2=h_2=6081.  Thus the rational relation rank is at
most 9826-6081=3745.  The modular lower bound 3745 therefore certifies the
rational rank and dim_Q R_2 exactly.
"""
from collections import defaultdict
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
EXPECTED_MONOMIALS = 9_826
EXPECTED_RELATION_RANK = 3_745
EXPECTED_QUOTIENT_DIMENSION = 6_081


def edge_set():
    edges = set()
    for facet in ambient_s6_facets():
        for u, v in combinations(facet, 2):
            edges.add((u, v))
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

    # Sparse column echelon form over F_p.  A column is theta_j*x_v.
    pivot_columns = {}
    pivot_rows = {}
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
                if pivot not in pivot_columns:
                    inverse = pow(column[pivot], PRIME - 2, PRIME)
                    normalized = {
                        row: (value * inverse) % PRIME
                        for row, value in column.items()
                        if value % PRIME
                    }
                    pivot_columns[pivot] = normalized
                    pivot_rows[pivot] = column_index
                    break
                factor = column[pivot]
                for row, value in pivot_columns[pivot].items():
                    updated = (column.get(row, 0) - factor * value) % PRIME
                    if updated:
                        column[row] = updated
                    elif row in column:
                        del column[row]

    pivots = sorted((row, pivot_rows[row]) for row in pivot_rows)
    digest = sha256(
        ("\n".join(f"{row},{col}" for row, col in pivots) + "\n").encode()
    ).hexdigest()
    return len(pivots), digest, pivots


def audit():
    rank, pivot_sha256, pivots = modular_degree_two_rank()
    assert rank == EXPECTED_RELATION_RANK, rank
    monomial_count = EXPECTED_MONOMIALS
    quotient_dimension_from_modular_lower_bound = monomial_count - rank
    assert quotient_dimension_from_modular_lower_bound == EXPECTED_QUOTIENT_DIMENSION

    return {
        "status": "EXACT_CERTIFICATE",
        "degree": 2,
        "coefficient_field_for_target": "Q",
        "modular_witness_field": f"F_{PRIME}",
        "degree_two_face_ring_basis_size": monomial_count,
        "degree_two_parameter_relations": 7 * 538,
        "parameter_relation_rank_mod_prime": rank,
        "pivot_pairs_sha256": pivot_sha256,
        "pivot_pairs_count": len(pivots),
        "hilbert_upper_bound_from_PL_sphere_CM_and_l.s.o.p.": 6081,
        "rational_relation_rank": rank,
        "rational_quotient_dimension": quotient_dimension_from_modular_lower_bound,
        "expected_h2": 6081,
        "proof": (
            "The modular pivot minor is nonzero over F_p, hence the same "
            "integer minor is nonzero over Q and rank_Q>=3745. The PL-sphere "
            "Cohen-Macaulay Hilbert-series theorem gives dim_Q A_2=h_2=6081, "
            "so rank_Q<=9826-6081=3745. Equality follows."
        ),
        "scope": (
            "Certifies the degree-2 quotient dimension and relation rank. "
            "It does not yet construct a quotient basis or multiplication "
            "matrices, and does not prove a Lefschetz map."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("Q6 AMBIENT S6 ARTINIAN DEGREE-2 AUDIT: PASS")
