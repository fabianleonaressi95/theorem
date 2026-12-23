#!/usr/bin/env python3
"""Exact rank stratification of Stachel's full 20-body revolute Jacobian.

The polynomial matrix represents the instantaneous hinge constraints after
invertible row/column rescalings. SymPy performs exact arithmetic over Q(t).
"""
from __future__ import annotations
import json
import sympy as sp
from sympy.polys.matrices import DomainMatrix

t = sp.symbols("t")
SIGNS = (-1, 1)


def skew(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def build_jacobian():
    faces = [(a, b, c) for a in SIGNS for b in SIGNS for c in SIGNS]
    dap_specs = []
    for i in range(3):
        for j in range(i + 1, 3):
            k = ({0, 1, 2} - {i, j}).pop()
            for si in SIGNS:
                for sj in SIGNS:
                    fa, fb = [None]*3, [None]*3
                    fa[i] = fb[i] = si
                    fa[j] = fb[j] = sj
                    fa[k], fb[k] = 1, -1
                    edge_t = 1-t if (i, j) == (0, 2) else t
                    P = [sp.Integer(0)]*3
                    P[i] = (1-edge_t)*si
                    P[j] = edge_t*sj
                    dap_specs.append((tuple(P), tuple(fa), tuple(fb)))

    body_ids = [("dap", i) for i in range(12)] + [("panel", f) for f in faces]
    body_index = {body: i for i, body in enumerate(body_ids)}
    J = sp.zeros(120, 120)
    row = 0

    for dap_id, (P, face_a, face_b) in enumerate(dap_specs):
        for face in (face_a, face_b):
            pc = 6*body_index[("panel", face)]
            dc = 6*body_index[("dap", dap_id)]
            # q(t)=3t^2-3t+1 is strictly positive on R. In physical
            # coordinates the relative lever arm is (P-s/3)/sqrt(2q).
            # Scale translational twist columns by sqrt(2), angular columns
            # by sqrt(q), and each point block by 3. This yields r3=3P-s.
            r3 = sp.Matrix([3*P[k]-face[k] for k in range(3)])
            S = skew(r3)
            for k in range(3):
                J[row+k, pc+k] = 3
                for ell in range(3):
                    J[row+k, pc+3+ell] = -S[k, ell]
                J[row+k, dc+k] = -3

            sx, sy, sz = face
            # Outward normal n=(sy*sz, sx*sz, sx*sy).
            # q1 and q2 are independent integer vectors in n-perp.
            q1 = (0, sx*sy, -sx*sz)
            q2 = (-2, sx*sy, sx*sz)
            for ell in range(3):
                J[row+3, pc+3+ell] = q1[ell]
                J[row+3, dc+3+ell] = -q1[ell]
                J[row+4, pc+3+ell] = q2[ell]
                J[row+4, dc+3+ell] = -q2[ell]
            row += 5

    assert row == 120
    return J, body_ids, dap_specs


def field_matrix(A):
    return DomainMatrix.from_Matrix(A).to_field()


def exact_rank(A):
    return field_matrix(A).rank()


def pivot_columns(A):
    _, pivots = field_matrix(A).rref()
    return list(pivots)


def factor_data(poly_expr):
    _, factors = sp.factor_list(poly_expr, t)
    data = []
    for factor, multiplicity in factors:
        poly = sp.Poly(factor, t, domain=sp.QQ)
        data.append({
            "factor": str(poly.as_expr()),
            "degree": int(poly.degree()),
            "multiplicity": multiplicity,
        })
    return data


def selected_minor(J, reverse=False):
    if not reverse:
        col_pivots = pivot_columns(J)
        row_pivots = pivot_columns(J.T)
    else:
        rev = list(reversed(range(J.cols)))
        col_rev = pivot_columns(J[:, rev])
        row_rev = pivot_columns(J.T[:, rev])
        col_pivots = [J.cols-1-i for i in col_rev]
        row_pivots = [J.rows-1-i for i in row_rev]
    return J.extract(row_pivots, col_pivots)


def audit():
    J, body_ids, dap_specs = build_jacobian()
    generic_rank = exact_rank(J)
    minor1 = selected_minor(J, reverse=False)
    minor2 = selected_minor(J, reverse=True)
    assert minor1.shape == (generic_rank, generic_rank)
    assert minor2.shape == (generic_rank, generic_rank)

    det1 = sp.factor(minor1.det(method="domain-ge"))
    det2 = sp.factor(minor2.det(method="domain-ge"))
    assert det1 != 0 and det2 != 0
    p1, p2 = sp.Poly(det1, t, domain=sp.QQ), sp.Poly(det2, t, domain=sp.QQ)
    common = sp.gcd(p1, p2).monic()

    rational_samples = [sp.Rational(0), sp.Rational(1, 4),
                        sp.Rational(1, 3), sp.Rational(1, 2),
                        sp.Rational(2, 3), sp.Rational(3, 4),
                        sp.Rational(1)]
    sample_ranks = {str(x): exact_rank(J.subs(t, x)) for x in rational_samples}

    # If gcd(det1,det2)=1, Bezout implies the two selected maximal minors
    # never vanish simultaneously over the algebraic closure. Since the
    # generic rank is r, every (r+1)-minor is identically zero, so every
    # specialization has rank exactly r.
    all_parameter_rank_proved = (generic_rank == 113 and common.degree() == 0)
    return {
        "status": "PASS" if all_parameter_rank_proved else "PARTIAL",
        "matrix_shape": [120, 120],
        "bodies": len(body_ids),
        "DAP_sectors": len(dap_specs),
        "revolute_incidences": 24,
        "exact_generic_rank_over_Q_of_t": generic_rank,
        "exact_generic_nullity": 120-generic_rank,
        "selected_minor_1_determinant": str(det1),
        "selected_minor_1_factorization": factor_data(det1),
        "selected_minor_2_determinant": str(det2),
        "selected_minor_2_factorization": factor_data(det2),
        "gcd_of_two_maximal_minor_determinants": str(common.as_expr()),
        "gcd_degree": int(common.degree()),
        "exact_rational_specialization_ranks": sample_ranks,
        "constant_rank_on_all_parameter_values_proved": all_parameter_rank_proved,
        "proof_explanation": (
            "Generic rank r makes every (r+1)-minor identically zero. If two "
            "r-minors have coprime determinants, they have no common zero; "
            "at every specialization at least one r-minor is nonzero. Hence "
            "the specialized rank is exactly r everywhere."
        ),
        "epistemic_status": (
            "EXACT_CONSTANT_RANK_113_FOR_ALL_COMPLEX_t"
            if all_parameter_rank_proved else
            "EXACT_GENERIC_RANK; FULL_SPECIALIZATION_LOCUS_NOT_YET_PROVED"
        )
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
