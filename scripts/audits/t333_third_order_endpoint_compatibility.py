#!/usr/bin/env python3
"""T333: exact third-order compatibility at the M_T endpoint.

The real projective direction [1:1:1] from T332 is tested against every
second-order acceleration compatible with it.  The acceleration family is
parameterized exactly; the third derivative equations are projected to
ker(J.T), eliminating the unknown jerk.  The resulting polynomial ideal is
computed over QQ.  This is a local third-order test, not a finite-motion proof.
"""
from __future__ import annotations

import json
from sympy import Matrix, Rational, symbols, groebner, Poly
from sympy.polys.domains import QQ

from scripts.audits.t330_exact_endpoint_jacobian_rank import (
    cross, sub, dot, unit_basis_perp, endpoint_jacobian,
)
from scripts.audits.t331_second_order_endpoint_obstruction import (
    MASK, geometry_and_records, forcing,
)
from scripts.audits.t332_reduced_quadratic_obstruction_locus import (
    quotient_kernel_basis,
)


def third_order_forcing(velocity, acceleration, poses, records, body_index):
    """Third derivative forcing for 3 point and 2 co-rotating angular rows."""
    out = []
    for rec in records:
        ip = 6 * body_index[rec["panel"]]
        idp = 6 * body_index[rec["dap"]]
        op, od, point = poses[rec["panel"]], poses[rec["dap"]], rec["point"]
        rp, rd = sub(point, op), sub(point, od)
        wp = tuple(velocity[ip+3+k] for k in range(3))
        wd = tuple(velocity[idp+3+k] for k in range(3))
        ap = tuple(acceleration[ip+3+k] for k in range(3))
        ad = tuple(acceleration[idp+3+k] for k in range(3))

        # d^3/dt^3 (p + R r), with body-frame r fixed.
        jp = tuple(
            cross(ap, cross(wp, rp))[k] * 2
            + cross(wp, cross(ap, rp))[k]
            + cross(wp, cross(wp, cross(wp, rp)))[k]
            for k in range(3)
        )
        jd = tuple(
            cross(ad, cross(wd, rd))[k] * 2
            + cross(wd, cross(ad, rd))[k]
            + cross(wd, cross(wd, cross(wd, rd)))[k]
            for k in range(3)
        )
        out.extend(jp[k] - jd[k] for k in range(3))

        wdiff = sub(wp, wd)
        adiff = sub(ap, ad)
        for q in unit_basis_perp(rec["axis"]):
            qdot = cross(wp, q)
            qddot = tuple(
                cross(ap, q)[k] + cross(wp, cross(wp, q))[k]
                for k in range(3)
            )
            # d^2/dt^2 [q(t) . (omega_p - omega_d)] = 0.
            out.append(dot(qddot, wdiff) + 2*dot(qdot, adiff))
    return Matrix(out)


def audit():
    J, _ = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    K, internal = quotient_kernel_basis(J, Matrix.hstack(
        *[endpoint_jacobian(MASK)[1][:, i] for i in range(6)]
    ))
    if len(K) != 9 or len(internal) != 3:
        raise AssertionError("unexpected T332 internal tangent quotient")

    # The T332 real projective direction, represented by [1:1:1].
    velocity = internal[0] + internal[1] + internal[2]
    if J*velocity != Matrix.zeros(120, 1):
        raise AssertionError("candidate velocity is not in ker(J)")

    Q = forcing(velocity, poses, records, body_index)
    acceleration_solution, parameters = J.gauss_jordan_solve(-Q)
    params = sorted(set().union(*(entry.free_symbols for entry in acceleration_solution)),
                    key=str)
    if len(params) != 9:
        raise AssertionError(f"expected nine acceleration gauge/kernel parameters, got {len(params)}")
    if J*acceleration_solution + Q != Matrix.zeros(120, 1):
        raise AssertionError("exact second-order acceleration family is invalid")

    left = J.T.nullspace()
    L = Matrix.hstack(*left).T
    cubic = L * third_order_forcing(
        velocity, acceleration_solution, poses, records, body_index
    )
    equations = [entry.expand() for entry in cubic if entry != 0]
    if not equations:
        raise AssertionError("third-order obstruction unexpectedly vanishes identically")

    # Groebner basis of all third-order solvability equations in the full
    # nine-parameter affine acceleration family.  A unit ideal is an exact
    # obstruction; a proper ideal means only that third order survives.
    gb = groebner(equations, *params, order="grevlex", domain=QQ)
    unit_ideal = any(p.as_expr() == 1 for p in gb.polys)
    max_degree = max(Poly(p, *params, domain=QQ).total_degree() for p in equations)
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_THIRD_ORDER_COMPATIBILITY_IDEAL",
        "matching_mask": MASK,
        "candidate_internal_projective_direction": [1, 1, 1],
        "jacobian_rank": int(J.rank()),
        "right_kernel_dimension": len(K),
        "left_kernel_dimension": len(left),
        "second_order_acceleration_family_dimension": len(params),
        "third_order_projected_equation_count": len(equations),
        "third_order_equation_max_degree": int(max_degree),
        "groebner_basis_size": len(gb.polys),
        "third_order_ideal_is_unit": bool(unit_ideal),
        "groebner_basis": [str(p.as_expr()) for p in gb.polys],
        "checks": {
            "candidate_velocity_in_kernel": J*velocity == Matrix.zeros(120, 1),
            "acceleration_family_solves_second_order": J*acceleration_solution + Q == Matrix.zeros(120, 1),
            "all_24_hinges_differentiated": len(records) == 24,
            "third_order_projection_exact_over_QQ": all(
                Poly(p, *params, domain=QQ).total_degree() <= 2 for p in equations
            ),
        },
        "interpretation": (
            "The projected third-order equations are imposed on the complete "
            "nine-parameter family of accelerations solving the second-order "
            "equations for the T332 real internal direction. A unit Groebner ideal "
            "would rule out a C3 configuration curve with this tangent in this "
            "ideal hinge model. A proper ideal establishes only third-order "
            "compatibility, not fourth-order or finite integrability."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T333 exact third-order compatibility audit failed")
