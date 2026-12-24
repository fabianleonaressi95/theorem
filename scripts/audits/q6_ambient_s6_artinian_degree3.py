#!/usr/bin/env python3
"""Degree-three Hilbert/rank audit for the Q6 ambient S6 Artinian reduction.

This is deliberately a theorem-derived dimension certificate, not a claimed
sparse Gaussian-elimination witness. The degree-three face-ring monomials
are counted by their supports: cubes, repeated-edge monomials, and
squarefree triangles. Cohen--Macaulayness of the PL sphere and the certified
l.s.o.p. imply dim A_3=h_3. Subtracting from the face-ring dimension gives
the exact rank of the degree-three parameter-relation span over Q.
"""
from itertools import combinations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.q6_ambient_s6_f_vector import EXPECTED_H, ambient_s6_facets


def degree_three_face_ring_counts():
    edges = set()
    triangles = set()
    for facet in ambient_s6_facets():
        edges.update(combinations(facet, 2))
        triangles.update(combinations(facet, 3))
    assert len(edges) == 9_288
    assert len(triangles) == 54_832
    cubes = 538
    repeated_edge_monomials = 2 * len(edges)
    squarefree_triangles = len(triangles)
    total = cubes + repeated_edge_monomials + squarefree_triangles
    assert total == 73_946
    return {
        "cubes": cubes,
        "repeated_edge_monomials": repeated_edge_monomials,
        "squarefree_triangle_monomials": squarefree_triangles,
        "total": total,
    }


def audit():
    counts = degree_three_face_ring_counts()
    quotient_dimension = EXPECTED_H[3]
    relation_rank = counts["total"] - quotient_dimension
    relation_columns = 7 * (538 + 9_288)
    assert quotient_dimension == 16_427
    assert relation_rank == 57_519
    assert relation_columns == 68_782
    assert relation_columns - relation_rank == 11_263
    return {
        "status": "EXACT_THEOREM_CONSEQUENCE",
        "degree": 3,
        "coefficient_field": "Q",
        "face_ring_monomial_counts": counts,
        "degree_three_parameter_relation_columns": relation_columns,
        "degree_three_parameter_relation_rank_over_Q": relation_rank,
        "degree_three_parameter_generator_syzygy_dimension": relation_columns - relation_rank,
        "artinian_quotient_dimension": quotient_dimension,
        "hilbert_value": EXPECTED_H[3],
        "basis_status": "OPEN_NOT_MATERIALIZED",
        "rank_witness_status": "THEOREM_DERIVED_FROM_COHEN_MACAULAYNESS_AND_CERTIFIED_LSOP",
        "proof": (
            "The ambient complex is the explicitly constructed PL 6-sphere, "
            "so its Stanley-Reisner ring is Cohen-Macaulay over Q. The seven "
            "linear forms are an l.s.o.p. by the exact facet-restriction "
            "Vandermonde certificate. Therefore the Artinian reduction has "
            "Hilbert function h(Delta_6), and dim_Q A_3=h_3=16427. The degree-3 "
            "face-ring monomial basis has 73946 elements, so the relation "
            "span has dimension 73946-16427=57519."
        ),
        "scope": (
            "This proves the exact degree-three quotient dimension and "
            "parameter-relation rank by the Cohen--Macaulay Hilbert theorem. "
            "It does not provide a modular minor, explicit quotient basis, "
            "multiplication matrix, or Lefschetz determinant."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("Q6 AMBIENT S6 ARTINIAN DEGREE-3 HILBERT AUDIT: PASS")
