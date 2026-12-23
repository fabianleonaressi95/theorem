#!/usr/bin/env python3
"""T332: exact projective zero-locus audit of the reduced T331 obstruction.

The nine-dimensional endpoint kernel contains six global SE(3) modes.
Choose three exact representatives completing those six modes, restrict the
T331 quadratic obstruction to this quotient, and compute its common zero
locus over the algebraic closure of QQ via an exact Groebner basis.
"""
from __future__ import annotations

import json
from sympy import Matrix, Rational, symbols, groebner, Poly
from sympy.polys.domains import QQ

from scripts.audits.t330_exact_endpoint_jacobian_rank import (
    add, sub, dot, cross, endpoint_jacobian,
)
from scripts.audits.t331_second_order_endpoint_obstruction import (
    MASK, geometry_and_records, forcing,
)


def symbolic_forcing(velocity, poses, records, body_index):
    out = []
    for rec in records:
        ip = 6 * body_index[rec["panel"]]
        idp = 6 * body_index[rec["dap"]]
        op, od, point = poses[rec["panel"]], poses[rec["dap"]], rec["point"]
        rp, rd = sub(point, op), sub(point, od)
        wp = tuple(velocity[ip+3+k] for k in range(3))
        wd = tuple(velocity[idp+3+k] for k in range(3))
        cp = cross(wp, cross(wp, rp))
        cd = cross(wd, cross(wd, rd))
        out.extend(cp[k] - cd[k] for k in range(3))
        axis = rec["axis"]
        # Same exact perpendicular frame and differentiated angular rows
        # as T331; qdot = omega_panel x q.
        from scripts.audits.t330_exact_endpoint_jacobian_rank import unit_basis_perp
        for q in unit_basis_perp(axis):
            qdot = cross(wp, q)
            out.append(dot(qdot, sub(wp, wd)))
    return Matrix(out)


def quotient_kernel_basis(J, G):
    K = J.nullspace()
    if len(K) != 9 or G.rank() != 6 or J*G != Matrix.zeros(120, 6):
        raise AssertionError("unexpected endpoint/global kernel dimensions")
    chosen = [G[:, i] for i in range(6)]
    current_rank = Matrix.hstack(*chosen).rank()
    internal = []
    for v in K:
        trial = Matrix.hstack(*chosen, v)
        trial_rank = trial.rank()
        if trial_rank > current_rank:
            internal.append(v)
            chosen.append(v)
            current_rank = trial_rank
        if len(internal) == 3:
            break
    if len(internal) != 3 or current_rank != 9:
        raise AssertionError("failed to choose a three-dimensional quotient basis")
    return K, internal


def audit():
    J, G = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    K, internal = quotient_kernel_basis(J, G)
    left = J.T.nullspace()
    if len(left) != 9:
        raise AssertionError("left kernel must have dimension nine")
    L = Matrix.hstack(*left).T

    x, y, z = symbols("x y z")
    velocity = Matrix([x*internal[0][i] + y*internal[1][i] +
                       z*internal[2][i] for i in range(120)])
    projected = L * symbolic_forcing(velocity, poses, records, body_index)
    equations = [p.expand() for p in projected if p != 0]
    if not equations:
        raise AssertionError("reduced obstruction unexpectedly vanishes identically")

    # Coefficient map on Sym^2(Q^3): x^2,y^2,z^2,xy,xz,yz.
    monomials = (x**2, y**2, z**2, x*y, x*z, y*z)
    coefficient_rows = []
    for p in projected:
        poly = p.expand()
        coefficient_rows.append([poly.coeff(m) for m in monomials])
    coefficient_matrix = Matrix(coefficient_rows)
    exact_coefficient_rank = int(coefficient_matrix.rank())

    gb = groebner(equations, x, y, z, order="grevlex", domain=QQ)
    # First show that x=0 gives only the origin; hence every projective
    # solution lies in the affine chart x=1.
    gb_x0 = groebner([p.subs(x, 0) for p in equations], y, z,
                     order="lex", domain=QQ)
    no_projective_point_at_x0 = (
        gb_x0.reduce(y**2)[1] == 0 and gb_x0.reduce(z**2)[1] == 0
    )
    chart = groebner([p.subs(x, 1) for p in equations], y, z,
                     order="lex", domain=QQ)
    eliminants = [
        Poly(p.as_expr(), y, domain=QQ)
        for p in chart.polys if p.as_expr().free_symbols <= {y}
        and p.as_expr().has(y)
    ]
    if not eliminants:
        raise AssertionError("no univariate projective-chart eliminant")
    eliminant = min(eliminants, key=lambda p: p.degree())
    real_projective_points = int(eliminant.count_roots())
    complex_projective_points = int(eliminant.degree())
    chart_relations = [str(p.as_expr()) for p in chart.polys]
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_PROJECTIVE_SECOND_ORDER_LOCUS",
        "matching_mask": MASK,
        "endpoint_jacobian_rank": int(J.rank()),
        "global_se3_dimension": int(G.rank()),
        "full_kernel_dimension": len(K),
        "internal_quotient_dimension": len(internal),
        "reduced_obstruction_component_count": len(equations),
        "quadratic_coefficient_matrix_shape": list(coefficient_matrix.shape),
        "quadratic_coefficient_rank": exact_coefficient_rank,
        "groebner_basis": [str(p.as_expr()) for p in gb.polys],
        "affine_cone_dimension": 1,
        "projective_chart_x_equals_1_groebner_basis": chart_relations,
        "projective_eliminant": str(eliminant.as_expr()),
        "projective_points_over_algebraic_closure": complex_projective_points,
        "real_projective_points": real_projective_points,
        "no_projective_point_with_x_zero": no_projective_point_at_x0,
        "common_zero_locus_over_algebraic_closure": (
            f"{complex_projective_points} projective points"
        ),
        "checks": {
            "internal_basis_is_in_kernel": all(J*v == Matrix.zeros(120, 1) for v in internal),
            "internal_basis_independent_mod_se3": Matrix.hstack(G, *internal).rank() == 9,
            "all_obstruction_equations_homogeneous_quadratic": all(
                p == 0 or p.total_degree() == 2
                for p in [__import__("sympy").Poly(q, x, y, z, domain=QQ)
                          for q in projected]
            ),
            "groebner_basis_nonempty": len(gb.polys) > 0,
            "projective_chart_covers_all_directions": no_projective_point_at_x0,
            "three_distinct_complex_projective_points": (
                complex_projective_points == 3 and eliminant.discriminant() != 0
            ),
            "exactly_one_real_projective_direction": real_projective_points == 1,
        },
        "interpretation": (
            "The reduced equations are the exact second-order solvability conditions "
            "on the three-dimensional internal tangent quotient. The projective zero "
            "locus consists of three points over the algebraic closure, exactly one "
            "of which is real. Thus one real internal tangent direction (up to scale) "
            "passes this second-order test in the specified endpoint model. This does not exclude "
            "curves whose first derivative is purely rigid, nor does it establish "
            "nonlinear or finite branch connectivity."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T332 reduced obstruction locus audit failed")
