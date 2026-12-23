#!/usr/bin/env python3
"""T335: exact fourth-order compatibility test at the M_T endpoint.

The T334 affine seven-plane of third-order-compatible accelerations is lifted
to the complete jerk family.  The fourth derivative forcing is projected to
ker(J.T), eliminating the unknown snap.  A Groebner computation over QQ
tests the resulting exact polynomial locus.  This is a finite-order local
test only; it is not a finite-motion certificate.
"""
from __future__ import annotations

import json
from sympy import Matrix, symbols, groebner, Poly
from sympy.polys.domains import QQ

from scripts.audits.t330_exact_endpoint_jacobian_rank import (
    cross, sub, dot, unit_basis_perp, endpoint_jacobian,
)
from scripts.audits.t331_second_order_endpoint_obstruction import (
    MASK, geometry_and_records, forcing,
)
from scripts.audits.t333_third_order_endpoint_compatibility import (
    third_order_forcing,
)


def fourth_order_forcing(velocity, acceleration, jerk, poses, records, body_index):
    """Fourth derivative forcing for point and co-rotating angular rows.

    The unknown snap enters linearly through J*snap and is removed by
    projection to the exact left kernel.  Here alpha is angular acceleration
    and beta is angular jerk.
    """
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
        bp = tuple(jerk[ip+3+k] for k in range(3))
        bd = tuple(jerk[idp+3+k] for k in range(3))

        def rotational_fourth(w, a, b, r):
            # d^4(Rr)/dt^4 with spatial angular velocity w,
            # angular acceleration a, and angular jerk b.
            return tuple(
                3*cross(b, cross(w, r))[k]
                + cross(w, cross(b, r))[k]
                + 3*cross(a, cross(a, r))[k]
                + 3*cross(a, cross(w, cross(w, r)))[k]
                + 2*cross(w, cross(a, cross(w, r)))[k]
                + cross(w, cross(w, cross(a, r)))[k]
                + cross(w, cross(w, cross(w, cross(w, r))))[k]
                for k in range(3)
            )

        fp = rotational_fourth(wp, ap, bp, rp)
        fd = rotational_fourth(wd, ad, bd, rd)
        out.extend(fp[k] - fd[k] for k in range(3))

        wdiff = sub(wp, wd)
        adiff = sub(ap, ad)
        bdiff = sub(bp, bd)
        for q in unit_basis_perp(rec["axis"]):
            qdot = cross(wp, q)
            qddot = tuple(
                cross(ap, q)[k] + cross(wp, cross(wp, q))[k]
                for k in range(3)
            )
            qthird = tuple(
                cross(bp, q)[k]
                + 2*cross(ap, cross(wp, q))[k]
                + cross(wp, cross(ap, q))[k]
                + cross(wp, cross(wp, cross(wp, q)))[k]
                for k in range(3)
            )
            out.append(
                dot(qthird, wdiff)
                + 3*dot(qddot, adiff)
                + 3*dot(qdot, bdiff)
            )
    return Matrix(out)


def audit():
    J, _ = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    if J.shape != (120, 120) or len(records) != 24:
        raise AssertionError("expected the exact 120x120 / 24-hinge endpoint model")

    # Fix the T332 real internal tangent [1:1:1].
    from scripts.audits.t332_reduced_quadratic_obstruction_locus import quotient_kernel_basis
    _, internal = quotient_kernel_basis(J, endpoint_jacobian(MASK)[1])
    velocity = internal[0] + internal[1] + internal[2]
    if J*velocity != Matrix.zeros(120, 1):
        raise AssertionError("candidate velocity is not in ker(J)")

    # Reconstruct the complete T334 seven-dimensional acceleration plane.
    Q = forcing(velocity, poses, records, body_index)
    accel_general, _ = J.gauss_jordan_solve(-Q)
    accel_params = sorted(
        set().union(*(entry.free_symbols for entry in accel_general)), key=str
    )
    left = J.T.nullspace()
    L = Matrix.hstack(*left).T
    cubic = L * third_order_forcing(
        velocity, accel_general, poses, records, body_index
    )
    cubic_eqs = [entry.expand() for entry in cubic if entry != 0]
    from sympy import groebner as groebner_fn
    cubic_gb = groebner_fn(cubic_eqs, *accel_params, order="grevlex", domain=QQ)
    cubic_basis = [p.as_expr() for p in cubic_gb.polys]
    A, b = __import__("sympy").linear_eq_to_matrix(cubic_basis, accel_params)
    if int(A.rank()) != 2 or int(A.row_join(b).rank()) != 2:
        raise AssertionError("T334 affine acceleration locus no longer has rank (2,2)")
    accel_tuple = next(iter(__import__("sympy").linsolve((A, b), *accel_params)))
    accel_free = sorted(
        set().union(*(entry.free_symbols for entry in accel_tuple)) & set(accel_params),
        key=str,
    )
    if len(accel_free) != 7:
        raise AssertionError("T334 acceleration locus is not seven-dimensional")
    accel_symbols = symbols("a0:7")
    accel_relabel = dict(zip(accel_free, accel_symbols))
    acceleration = accel_general.xreplace(
        dict(zip(accel_params, accel_tuple))
    ).xreplace(accel_relabel)

    # Solve J*jerk = -third_order_forcing for the entire seven-parameter
    # acceleration plane; its nine free parameters are the jerk kernel.
    cubic_rhs = third_order_forcing(
        velocity, acceleration, poses, records, body_index
    )
    jerk_general, _ = J.gauss_jordan_solve(-cubic_rhs)
    # Some acceleration coordinates can disappear from the solved jerk
    # expression when the corresponding acceleration direction lies in the
    # kernel of the third-order forcing map.  They remain genuine coordinates
    # of the T334 affine acceleration plane and must still be retained in the
    # fourth-order ideal's ambient parameter ring.
    jerk_params = sorted(
        set(accel_symbols)
        | set().union(*(entry.free_symbols for entry in jerk_general)),
        key=str,
    )
    if len(accel_free) != 7 or len(jerk_params) != 16:
        raise AssertionError(
            "expected the full 7-dimensional acceleration plane plus "
            f"9 jerk-kernel coordinates, got {len(accel_free)} acceleration "
            f"and {len(jerk_params) - len(accel_symbols)} jerk/visible coordinates "
            f"(total {len(jerk_params)})"
        )
    if J*jerk_general + cubic_rhs != Matrix.zeros(120, 1):
        raise AssertionError("jerk family does not solve the third-order equations")

    fourth = L * fourth_order_forcing(
        velocity, acceleration, jerk_general, poses, records, body_index
    )
    equations = [entry.expand() for entry in fourth if entry != 0]
    if not equations:
        raise AssertionError("fourth-order projected obstruction vanished unexpectedly")

    # Keep the exact ideal itself as the result, with bounded algebraic
    # diagnostics.  Groebner reduction is exact over QQ.
    gb4 = groebner_fn(equations, *jerk_params, order="grevlex", domain=QQ)
    basis = [p.as_expr() for p in gb4.polys]
    unit = any(p == 1 for p in basis)
    degrees = [Poly(e, *jerk_params, domain=QQ).total_degree() for e in equations]
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_FOURTH_ORDER_COMPATIBILITY_IDEAL",
        "matching_mask": MASK,
        "candidate_internal_projective_direction": [1, 1, 1],
        "acceleration_locus_dimension": len(accel_free),
        "jerk_family_parameter_count": len(jerk_params),
        "fourth_order_projected_equation_count": len(equations),
        "fourth_order_max_degree": int(max(degrees)),
        "fourth_order_groebner_basis_size": len(basis),
        "fourth_order_ideal_is_unit": bool(unit),
        "fourth_order_groebner_basis": [str(e) for e in basis],
        "checks": {
            "candidate_velocity_in_kernel": J*velocity == Matrix.zeros(120, 1),
            "T334_rank_two_affine_acceleration_locus": int(A.rank()) == 2 and int(A.row_join(b).rank()) == 2,
            "seven_acceleration_parameters": len(accel_free) == 7,
            "complete_jerk_family_solves_third_order": J*jerk_general + cubic_rhs == Matrix.zeros(120, 1),
            "all_24_hinges_differentiated": len(records) == 24,
            "fourth_order_projection_exact_over_QQ": all(
                Poly(e, *jerk_params, domain=QQ).domain == QQ for e in equations
            ),
        },
        "interpretation": (
            "The projected fourth-order ideal tests whether any acceleration "
            "on the T334 seven-plane admits a jerk and snap-compatible fourth "
            "derivative in the ideal endpoint hinge model. A unit ideal excludes "
            "fourth-order continuation of this tangent; a proper ideal is only "
            "a necessary fourth-order compatibility result, not a finite-motion proof."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T335 exact fourth-order compatibility audit failed")
