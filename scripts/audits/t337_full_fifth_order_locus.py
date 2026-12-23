#!/usr/bin/env python3
"""T337: exact fifth-order equations on the full fourteen-parameter T335 locus.

Starting from the real internal tangent [1:1:1], reconstruct the complete
fourth-order compatibility locus, parameterize all fourteen free coordinates,
solve for a compatible fourth pose derivative (snap) over that locus, and
project the fifth-order forcing to ker(J.T). The resulting Groebner ideal is
computed over QQ in all fourteen parameters. A unit ideal excludes every
fifth-order extension on this affine locus; a proper ideal gives only a
necessary compatibility locus, not nonlinear integrability or a finite path.
"""
from __future__ import annotations

import json
from sympy import Matrix, Rational, symbols, groebner, linear_eq_to_matrix, linsolve, simplify
from sympy.polys.domains import QQ

from scripts.audits.t330_exact_endpoint_jacobian_rank import (
    cross, sub, dot, unit_basis_perp, endpoint_jacobian,
)
from scripts.audits.t331_second_order_endpoint_obstruction import (
    MASK, geometry_and_records, forcing,
)
from scripts.audits.t332_reduced_quadratic_obstruction_locus import quotient_kernel_basis
from scripts.audits.t333_third_order_endpoint_compatibility import third_order_forcing
from scripts.audits.t335_fourth_order_endpoint_compatibility import fourth_order_forcing


def rotational_derivative_five(w, alpha, beta, gamma, r):
    """Compute d^5(R(t)r)/dt^5 at 0 by exact Taylor recurrence.

    Spatial angular velocity has Taylor coefficients
    w, alpha, beta/2!, gamma/3!. The omitted fourth coefficient is the
    unknown fifth-pose-jet angular component; its contribution is linear
    in the original Jacobian and disappears after left-kernel projection.
    """
    wc = [w, alpha, tuple(x / 2 for x in beta),
          tuple(x / 6 for x in gamma)]
    u = [r]
    zero = (0, 0, 0)
    for n in range(5):
        total = [0, 0, 0]
        for i in range(min(n, 3) + 1):
            term = cross(wc[i], u[n-i])
            total = [total[k] + term[k] for k in range(3)]
        u.append(tuple(x / Rational(n+1) for x in total))
    return tuple(Rational(120) * x for x in u[5])


def fifth_order_forcing(velocity, acceleration, jerk, snap,
                        poses, records, body_index):
    """Fifth derivative forcing with unknown fifth pose jet removed."""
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
        cp = tuple(snap[ip+3+k] for k in range(3))
        cd = tuple(snap[idp+3+k] for k in range(3))
        fp = rotational_derivative_five(wp, ap, bp, cp, rp)
        fd = rotational_derivative_five(wd, ad, bd, cd, rd)
        out.extend(fp[k] - fd[k] for k in range(3))

        # q(t) is the panel's transported hinge-axis direction:
        # q' = omega_panel x q. The fifth derivative of
        # q(t).(omega_panel-omega_DAP) is computed from Taylor coefficients.
        wc = [wp, ap, tuple(x/2 for x in bp), tuple(x/6 for x in cp)]
        wdiff_coeff = [
            sub(wp, wd), sub(ap, ad),
            tuple((bp[k]-bd[k])/2 for k in range(3)),
            tuple((cp[k]-cd[k])/6 for k in range(3)),
            (0, 0, 0), (0, 0, 0),
        ]
        # The two angular rows use exactly the perpendicular frame from T330.
        for q0 in unit_basis_perp(rec["axis"]):
            qcoeff = [q0]
            for n in range(5):
                total = [0, 0, 0]
                for i in range(min(n, 3) + 1):
                    term = cross(wc[i], qcoeff[n-i])
                    total = [total[k] + term[k] for k in range(3)]
                qcoeff.append(tuple(x/Rational(n+1) for x in total))
            coefficient = sum(
                dot(qcoeff[i], wdiff_coeff[5-i]) for i in range(6)
            )
            out.append(Rational(120) * coefficient)
    return Matrix(out)


def audit():
    J, G = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    _, internal = quotient_kernel_basis(J, G)
    velocity = internal[0] + internal[1] + internal[2]
    left = J.T.nullspace()
    L = Matrix.hstack(*left).T
    if J.shape != (120, 120) or len(records) != 24 or len(left) != 9:
        raise AssertionError("unexpected endpoint model dimensions")
    if J*velocity != Matrix.zeros(120, 1):
        raise AssertionError("candidate velocity is not in ker(J)")

    # Rebuild the T334 seven-plane and complete T335 jerk family.
    accel_general, _ = J.gauss_jordan_solve(
        -forcing(velocity, poses, records, body_index)
    )
    accel_params = sorted(
        set().union(*(e.free_symbols for e in accel_general)), key=str
    )
    cubic = L * third_order_forcing(
        velocity, accel_general, poses, records, body_index
    )
    cubic_eqs = [e.expand() for e in cubic if e != 0]
    gb3 = groebner(cubic_eqs, *accel_params, order="grevlex", domain=QQ)
    A, b = linear_eq_to_matrix([p.as_expr() for p in gb3.polys], accel_params)
    if A.rank() != 2 or A.row_join(b).rank() != 2:
        raise AssertionError("T334 affine acceleration plane changed")
    accel_solution = next(iter(linsolve((A, b), *accel_params)))
    accel_free = sorted(
        set().union(*(e.free_symbols for e in accel_solution)) & set(accel_params),
        key=str,
    )
    accel_symbols = symbols("a0:7")
    acceleration = accel_general.xreplace(
        dict(zip(accel_params, accel_solution))
    ).xreplace(dict(zip(accel_free, accel_symbols)))
    cubic_rhs = third_order_forcing(
        velocity, acceleration, poses, records, body_index
    )
    jerk_general, _ = J.gauss_jordan_solve(-cubic_rhs)
    jerk_params = sorted(
        set(accel_symbols)
        | set().union(*(e.free_symbols for e in jerk_general)),
        key=str,
    )
    fourth = L * fourth_order_forcing(
        velocity, acceleration, jerk_general, poses, records, body_index
    )
    fourth_eqs = [e.expand() for e in fourth if e != 0]
    gb4 = groebner(fourth_eqs, *jerk_params, order="grevlex", domain=QQ)
    if any(p.as_expr() == 1 for p in gb4.polys):
        raise AssertionError("T335 fourth-order ideal unexpectedly became unit")

    # Parameterize the complete fourteen-dimensional T335 locus.
    # Rename the existing jerk-kernel coordinates before linsolve.
    # SymPy's default linsolve parameters are tau0, tau1, ...; the jerk
    # family already uses those names, so leaving them unchanged silently
    # aliases independent coordinates and corrupts the affine parametrization.
    renamed_params = symbols("z0:16")
    rename = dict(zip(jerk_params, renamed_params))
    basis4_renamed = [p.as_expr().xreplace(rename) for p in gb4.polys]
    A4, b4 = linear_eq_to_matrix(basis4_renamed, renamed_params)
    solution4 = next(iter(linsolve((A4, b4), *renamed_params)))
    free4 = sorted(set().union(*(e.free_symbols for e in solution4)), key=str)
    if len(free4) != 14:
        raise AssertionError('expected 14 parameters on T335 locus, got ' + str(len(free4)))
    substitutions = {x: e for x, e in zip(jerk_params, solution4)}
    # Substitute simultaneously: free coordinates must remain independent,
    # not be recursively replaced by other coordinates' expressions.
    acceleration_locus = acceleration.subs(substitutions, simultaneous=True)
    jerk_locus = jerk_general.subs(substitutions, simultaneous=True)
    # Verify the affine solve against the Groebner basis before checking
    # the original projection. This localizes a failure to linsolve or to
    # the relationship between the Groebner basis and source equations.
    basis_residual = [
        simplify(p.as_expr().xreplace(rename).subs(
            {z: solution4[i] for i, z in enumerate(renamed_params)},
            simultaneous=True,
        ))
        for p in gb4.polys
    ]
    if any(x != 0 for x in basis_residual):
        raise AssertionError(
            "linsolve did not solve renamed Groebner basis: "
            + repr([str(x)[:240] for x in basis_residual if x != 0][:3])
        )
    fourth_projected_locus = fourth.subs(substitutions, simultaneous=True)
    projected_residual = [simplify(x) for x in fourth_projected_locus]
    if any(x != 0 for x in projected_residual):
        missing = sorted(set().union(*(e.free_symbols for e in fourth)) - set(jerk_params), key=str)
        residual = [str(x)[:240] for x in projected_residual if x != 0]
        raise AssertionError(
            "Groebner basis solves but original projection remains nonzero; "
            + "missing variables=" + repr([str(x) for x in missing])
            + "; residual=" + repr(residual[:2])
        )
    fourth_locus = fourth_order_forcing(velocity, acceleration_locus, jerk_locus, poses, records, body_index)
    forcing_projection_residual = (L * fourth_locus - fourth_projected_locus).applyfunc(simplify)
    if any(x != 0 for x in forcing_projection_residual):
        raise AssertionError('full forcing and projected T335 equations disagree after substitution')
    snap_general, snap_parameters = J.gauss_jordan_solve(-fourth_locus)
    snap_locus = snap_general.xreplace({x: Rational(0) for x in snap_parameters})
    snap_residual = (J*snap_locus + fourth_locus).applyfunc(simplify)
    if any(x != 0 for x in snap_residual):
        raise AssertionError('symbolic snap does not solve fourth-order equations')
    fifth = L * fifth_order_forcing(velocity, acceleration_locus, jerk_locus, snap_locus, poses, records, body_index)
    fifth_eqs = [e.expand() for e in fifth if e != 0]
    if fifth_eqs:
        gb5 = groebner(fifth_eqs, *free4, order='grevlex', domain=QQ)
        basis5 = [p.as_expr() for p in gb5.polys]
        unit5 = any(p.as_expr() == 1 for p in gb5.polys)
    else:
        basis5, unit5 = [], False
    degrees5 = [int(__import__('sympy').Poly(e, *free4, domain=QQ).total_degree()) for e in fifth_eqs]
    result = {
        "status": "PASS",
        "fifth_order_classification": "NO_FIFTH_ORDER_SOLUTIONS_ON_FULL_T335_LOCUS" if unit5 else "FIFTH_ORDER_COMPATIBILITY_LOCUS_COMPUTED",
        "epistemic_status": "EXACT_FIFTH_ORDER_FULL_LOCUS_IDEAL",
        "matching_mask": MASK,
        "candidate_internal_projective_direction": [1, 1, 1],
        "fourth_order_ideal_basis_size": len(gb4.polys),
        "fourth_order_locus_free_parameters": len(free4),
        "snap_kernel_free_parameters": len(snap_parameters),
        "fifth_order_projected_equation_count": len(fifth_eqs),
        "fifth_order_max_degree": max(degrees5, default=0),
        "fifth_order_groebner_basis_size": len(basis5),
        "fifth_order_ideal_is_unit": bool(unit5),
        "fifth_order_groebner_basis": [str(e) for e in basis5],
        "fifth_order_projected_equations": [str(e) for e in fifth_eqs],
        
        "checks": {
            "candidate_velocity_in_kernel": J*velocity == Matrix.zeros(120, 1),
            "T334_seven_plane_reconstructed": len(accel_free) == 7,
            "T335_fourth_order_locus_proper": not any(p.as_expr() == 1 for p in gb4.polys),
            "full_T335_parameterization_satisfies_fourth_order": all(x == 0 for x in projected_residual),
            "projected_full_forcing_consistency": L*fourth_locus == fourth_projected_locus,
            "symbolic_snap_solves_fourth_order_equations": all(x == 0 for x in snap_residual),
            "fifth_order_equations_exact_over_QQ": all(__import__("sympy").Poly(e, *free4, domain=QQ).domain == QQ for e in fifth_eqs),
            "all_24_hinges_used": len(records) == 24,
        },
        "interpretation": (
            "The fifth-order equations are imposed symbolically on all fourteen "
            "parameters of the T335 locus. A unit ideal excludes every fifth-order "
            "extension on this affine locus; a proper ideal gives only a necessary "
            "algebraic compatibility locus. Neither proves convergence or a finite path."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T337 full-locus fifth-order computation failed its invariant checks")
