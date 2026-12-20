#!/usr/bin/env python3
"""Exact Lefschetz audit for the 7-vertex Csaszar triangulated torus.

All computations are over Q using SymPy exact matrices.  The script:
  * builds the Csaszar complex from the two cyclic triangle orbits;
  * checks the l.s.o.p. restrictions on all 14 facets;
  * constructs A=Q[Delta]/(theta_0,theta_1,theta_2) in degrees 1,2,3;
  * computes the degree-two interior socle as the radical of
    A^1 x A^2 -> A^3;
  * searches for a rational ell for which ell:B^1->B^2 and
    ell^3:B^0->B^3 are isomorphisms;
  * emits exact matrices and determinant certificates.

Requires Python 3.11+ and SymPy.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path
from sympy import Matrix, Integer

N = 7
FACETS = sorted({
    tuple(sorted(((a + s) % N for a in base)))
    for base in ((0, 1, 3), (0, 2, 3))
    for s in range(N)
})
FACE_SETS = {frozenset()}
for facet in FACETS:
    for r in (1, 2, 3):
        FACE_SETS.update(frozenset(c) for c in itertools.combinations(facet, r))
VERTICES = list(range(N))
D1 = [(i,) for i in VERTICES]
D2 = [m for m in itertools.combinations_with_replacement(VERTICES, 2)
      if frozenset(m) in FACE_SETS]
D3 = [m for m in itertools.combinations_with_replacement(VERTICES, 3)
      if frozenset(m) in FACE_SETS]
I2 = {m: i for i, m in enumerate(D2)}
I3 = {m: i for i, m in enumerate(D3)}

# theta_0=sum x_i, theta_1=sum i*x_i, theta_2=sum i^2*x_i.
COEFF = {i: (Integer(1), Integer(i), Integer(i*i)) for i in VERTICES}
THETA = Matrix([[COEFF[i][r] for i in VERTICES] for r in range(3)])


def relation_matrix(monomials, previous, index):
    """Rows are m*theta_r for each previous-degree face monomial m."""
    rows = []
    for m in previous:
        for r in range(3):
            row = [Integer(0)] * len(monomials)
            for q in VERTICES:
                product = tuple(sorted(m + (q,)))
                if product in index:
                    row[index[product]] += COEFF[q][r]
            rows.append(row)
    return Matrix(rows)


def quotient_coordinates(rref, pivots, vector):
    """Coordinates modulo the relation rowspace in non-pivot columns."""
    v = Matrix([list(vector)])
    for row_index, pivot in enumerate(pivots):
        coeff = v[0, pivot]
        if coeff:
            v -= coeff * rref[row_index, :]
    free = [j for j in range(rref.cols) if j not in pivots]
    assert all(v[0, p] == 0 for p in pivots)
    return [v[0, j] for j in free]


def product_class(monomial, degree3_rref, piv3, top_scale):
    if monomial not in I3:
        return Integer(0)
    vector = [Integer(0)] * len(D3)
    vector[I3[monomial]] = Integer(1)
    return quotient_coordinates(degree3_rref, piv3, vector)[0] / top_scale


def verify_complex():
    assert len(FACETS) == 14
    assert len(D2) == 28 and len(D3) == 63
    assert len(FACE_SETS) == 1 + 7 + 21 + 14
    edge_incidence = {}
    for facet in FACETS:
        for edge in itertools.combinations(facet, 2):
            edge_incidence[tuple(sorted(edge))] = edge_incidence.get(tuple(sorted(edge)), 0) + 1
    assert len(edge_incidence) == 21 and set(edge_incidence.values()) == {2}
    for v in VERTICES:
        link_edges = set()
        for facet in FACETS:
            if v in facet:
                link_edges.add(tuple(sorted(set(facet) - {v})))
        link_vertices = {x for e in link_edges for x in e}
        assert len(link_vertices) == 6 and len(link_edges) == 6
        assert all(sum(x in e for e in link_edges) == 2 for x in link_vertices)
        reached = {next(iter(link_vertices))}
        frontier = list(reached)
        while frontier:
            x = frontier.pop()
            for e in link_edges:
                if x in e:
                    y = e[0] if e[1] == x else e[1]
                    if y not in reached:
                        reached.add(y)
                        frontier.append(y)
        assert reached == link_vertices


def main():
    verify_complex()
    facet_dets = [Matrix.hstack(*(THETA[:, v] for v in facet)).det()
                  for facet in FACETS]
    assert all(d != 0 for d in facet_dets)

    R1 = THETA
    R1r, piv1 = R1.rref()
    free1 = [j for j in range(R1.cols) if j not in piv1]
    assert R1.rank() == 3 and len(free1) == 4

    R2 = relation_matrix(D2, D1, I2)
    R2r, piv2 = R2.rref()
    free2 = [j for j in range(R2.cols) if j not in piv2]
    assert R2.shape == (21, 28)
    assert R2.rank() == 18 and len(free2) == 10

    R3 = relation_matrix(D3, D2, I3)
    R3r, piv3 = R3.rref()
    free3 = [j for j in range(R3.cols) if j not in piv3]
    assert R3.shape == (84, 63)
    assert R3.rank() == 62 and len(free3) == 1

    top = (0, 1, 3)
    assert top in I3
    top_vector = [Integer(0)] * len(D3)
    top_vector[I3[top]] = Integer(1)
    top_scale = quotient_coordinates(R3r, piv3, top_vector)[0]
    assert top_scale != 0

    # Perfect multiplication pairing A^1 x A^2 -> A^3.
    P = Matrix.zeros(len(free1), len(free2))
    for ai, vertex in enumerate(free1):
        for bi, col in enumerate(free2):
            P[ai, bi] = product_class(tuple(sorted(D2[col] + (vertex,))),
                                      R3r, piv3, top_scale)
    assert P.shape == (4, 10) and P.rank() == 4
    socle2_basis = P.nullspace()
    assert len(socle2_basis) == 6

    # Verify degree-one interior socle is zero by multiplication into A^2.
    socle1_map = Matrix.zeros(7 * len(free2), len(free1))
    for ai, vertex_class in enumerate(free1):
        for q in VERTICES:
            mon = tuple(sorted((vertex_class, q)))
            if mon in I2:
                vec = [Integer(0)] * len(D2)
                vec[I2[mon]] = Integer(1)
                coords = quotient_coordinates(R2r, piv2, vec)
            else:
                coords = [Integer(0)] * len(free2)
            for j, value in enumerate(coords):
                socle1_map[q * len(free2) + j, ai] = value
    assert socle1_map.rank() == 4

    # Triple intersection tensor on the quotient basis of A^1.
    triple = {}
    for i, vi in enumerate(free1):
        for j, vj in enumerate(free1):
            for k, vk in enumerate(free1):
                key = tuple(sorted((i, j, k)))
                if key not in triple:
                    triple[key] = product_class(tuple(sorted((vi, vj, vk))),
                                                R3r, piv3, top_scale)

    # Candidate rational Lefschetz elements, in the free-column basis of A^1.
    candidates = [
        [1, 1, 1, 1],
        [1, 2, 3, 4],
        [1, 4, 9, 16],
        [1, 8, 27, 64],
        [1, 3, 5, 7],
        [2, 3, 5, 7],
        [1, 5, 11, 17],
    ]
    candidates.extend(
        list(v) for v in itertools.product(range(-2, 3), repeat=4)
        if any(v)
    )
    witness = None
    Qell = None
    det_ell = None
    ell_cubed = None
    for coeffs in candidates:
        Q = Matrix.zeros(4, 4)
        for i in range(4):
            for j in range(4):
                Q[i, j] = sum(Integer(coeffs[k]) * triple[tuple(sorted((i, j, k)))]
                              for k in range(4))
        det = Q.det()
        cube = sum(Integer(coeffs[i]) * Integer(coeffs[j]) * Integer(coeffs[k])
                   * triple[tuple(sorted((i, j, k)))]
                   for i in range(4) for j in range(4) for k in range(4))
        if det != 0 and cube != 0:
            witness, Qell, det_ell, ell_cubed = coeffs, Q, det, cube
            break
    assert witness is not None
    assert Qell == Qell.T and Qell.rank() == 4

    result = {
        "object": "Csaszar 7-vertex torus exact Artinian/socle Lefschetz audit",
        "field": "QQ",
        "status": "EXACT_RATIONAL_WITNESS_FOR_FIXED_VANDERMONDE_LSOP",
        "complex": {
            "vertices": 7, "edges": 21, "facets": 14,
            "euler_characteristic": 0,
            "all_edge_incidences_two": True,
            "all_vertex_links_six_cycles": True
        },
        "lsop": {
            "forms": ["sum_i x_i", "sum_i i*x_i", "sum_i i^2*x_i"],
            "facet_determinants": [int(x) for x in facet_dets],
            "all_facet_restrictions_invertible": True
        },
        "artinian_dimensions": {
            "A1": 4, "A2": 10, "A3": 1,
            "relation_matrix_ranks": {"degree1": 3, "degree2": 18, "degree3": 62}
        },
        "interior_socle": {
            "degree1_dimension": 0,
            "degree2_dimension": len(socle2_basis),
            "degree2_basis_coordinates_in_A2_free_basis": [
                [str(x) for x in vec] for vec in socle2_basis
            ]
        },
        "B_dimensions": {"B0": 1, "B1": 4, "B2": 4, "B3": 1},
        "lefschetz_witness": {
            "ell_basis_A1_free_columns": free1,
            "ell_coefficients": [int(x) for x in witness],
            "ell_vertex_expression": " + ".join(
                f"{witness[i]}*x_{free1[i]}" for i in range(4)
            ),
            "matrix_Qell": [[str(Qell[i, j]) for j in range(4)] for i in range(4)],
            "determinant_Qell": str(det_ell),
            "rank_Qell": 4,
            "degree_ell_cubed": str(ell_cubed),
            "ell_cubed_nonzero": True
        },
        "claims_not_made": [
            "The fixed Vandermonde l.s.o.p. lies in the full open-dense set of all Lefschetz reductions in Theorem 9.2.",
            "The abstract triangulation has been given a rational geometric realization satisfying every additional hypothesis needed for a geometric interpretation.",
            "The Csaszar quotient is isomorphic to the Q6 GAP quotient."
        ]
    }
    out = Path("audits/Q6_TORUS_LEFSCHETZ_EXACT_WITNESS.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    print("CSASZAR TORUS EXACT LEFSCHETZ AUDIT")
    print("field=Q")
    print(f"f=(7,21,14), chi=0; vertex links=7 cycles: PASS")
    print(f"14/14 Vandermonde facet determinants nonzero: PASS")
    print(f"dim A1={7-R1.rank()} ; dim A2={28-R2.rank()} ; dim A3={63-R3.rank()}")
    print(f"pairing A1 x A2 -> A3: {P.shape}, rank={P.rank()}: PASS")
    print(f"degree-2 interior socle dimension={len(socle2_basis)}: PASS")
    print(f"degree-1 interior socle zero: rank={socle1_map.rank()}/4: PASS")
    print(f"dim B=(1,4,4,1): PASS")
    print(f"ell in A1 basis={list(witness)}")
    print(f"ell vertex expression={result['lefschetz_witness']['ell_vertex_expression']}")
    print(f"Q_ell={Qell.tolist()}")
    print(f"det(Q_ell)={det_ell}; rank={Qell.rank()}: PASS")
    print(f"deg(ell^3)={ell_cubed}: PASS")
    print(f"exact JSON certificate={out}: WRITTEN")


if __name__ == "__main__":
    main()
