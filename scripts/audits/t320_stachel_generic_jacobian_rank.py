#!/usr/bin/env python3
"""Generic exact rank of Stachel's full 20-body revolute Jacobian over Q(t).

The construction uses the analytical panel normals and octahedron-edge DAP
points. Sympy is used only for exact polynomial/rational-function arithmetic.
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
            # In coordinates scaled by sqrt(2), the panel centroid is
            # s/(3*sqrt(q)) and the DAP point is P/sqrt(q),
            # q=3t^2-3t+1. Multiplying the three angular columns of
            # each body by sqrt(q), and each hinge block by 3, gives
            # the polynomial relative lever arm 3P-s.
            r3 = sp.Matrix([3*P[k]-face[k] for k in range(3)])
            S = skew(r3)
            for k in range(3):
                J[row+k, pc+k] = 3
                for ell in range(3):
                    J[row+k, pc+3+ell] = -S[k, ell]
                J[row+k, dc+k] = -3

            sx, sy, sz = face
            # Outward normal is proportional to (sy*sz, sx*sz, sx*sy).
            # These are two independent integer vectors perpendicular to it.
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


def exact_domain_rank(A):
    return DomainMatrix.from_Matrix(A).convert_to_field().rank()


def exact_pivots(A):
    _, pivots = DomainMatrix.from_Matrix(A).convert_to_field().rref()
    return list(pivots)


def audit():
    J, body_ids, dap_specs = build_jacobian()
    generic_rank = exact_domain_rank(J)
    col_pivots = exact_pivots(J)
    row_pivots = exact_pivots(J.T)
    assert len(col_pivots) == generic_rank
    assert len(row_pivots) == generic_rank

    # A selected nonzero maximal minor certifies generic rank from below.
    # Its roots are only candidate exceptional parameters: other maximal
    # minors may remain nonzero there.
    minor = J.extract(row_pivots, col_pivots)
    minor_det = sp.factor(minor.det(method="domain-ge"))
    assert minor_det != 0
    minor_poly = sp.Poly(minor_det, t, domain=sp.QQ)
    _, factors = sp.factor_list(minor_poly.as_expr(), t)
    factor_data = []
    for factor, multiplicity in factors:
        poly = sp.Poly(factor, t, domain=sp.QQ)
        factor_data.append({
            "factor": str(poly.as_expr()),
            "degree": poly.degree(),
            "multiplicity": multiplicity,
        })

    half_rank = exact_domain_rank(J.subs(t, sp.Rational(1, 2)))
    rational_samples = [sp.Rational(1, 4), sp.Rational(1, 3),
                        sp.Rational(1, 2), sp.Rational(2, 3),
                        sp.Rational(3, 4)]
    sample_ranks = {
        str(x): exact_domain_rank(J.subs(t, x)) for x in rational_samples
    }

    return {
        "status": "PASS" if generic_rank == 113 and half_rank == 113 else "CHECK",
        "matrix_shape": [120, 120],
        "bodies": len(body_ids),
        "DAP_sectors": len(dap_specs),
        "revolute_incidences": 24,
        "exact_generic_rank_over_Q_of_t": generic_rank,
        "exact_generic_nullity": 120-generic_rank,
        "exact_rank_at_t_half": half_rank,
        "exact_rational_sample_ranks": sample_ranks,
        "selected_maximal_minor_determinant": str(minor_det),
        "selected_minor_factorization": factor_data,
        "exceptional_parameter_warning": (
            "Zeros of this one selected minor are candidate exceptional values only; "
            "they are not a complete rank-drop locus unless all maximal minors are analyzed."
        ),
        "epistemic_status": "EXACT_GENERIC_RANK_OVER_Q(t); SELECTED_MINOR_EXCEPTIONAL_CANDIDATES_ONLY"
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
