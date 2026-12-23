#!/usr/bin/env python3
"""T334: exact affine geometry of the T333 third-order-compatible accelerations."""
from __future__ import annotations
import json
from sympy import Matrix, groebner, linear_eq_to_matrix
from sympy.polys.domains import QQ
from scripts.audits.t330_exact_endpoint_jacobian_rank import endpoint_jacobian
from scripts.audits.t331_second_order_endpoint_obstruction import MASK, geometry_and_records, forcing
from scripts.audits.t332_reduced_quadratic_obstruction_locus import quotient_kernel_basis
from scripts.audits.t333_third_order_endpoint_compatibility import third_order_forcing

def audit():
    J, G = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    K, internal = quotient_kernel_basis(J, G)
    v = internal[0] + internal[1] + internal[2]
    Q = forcing(v, poses, records, body_index)
    acceleration, _ = J.gauss_jordan_solve(-Q)
    params = sorted(set().union(*(x.free_symbols for x in acceleration)), key=str)
    if len(params) != 9:
        raise AssertionError("expected nine acceleration parameters")
    left = J.T.nullspace()
    L = Matrix.hstack(*left).T
    cubic = L * third_order_forcing(v, acceleration, poses, records, body_index)
    equations = [x.expand() for x in cubic if x != 0]
    gb = groebner(equations, *params, order="grevlex", domain=QQ)
    exprs = [p.as_expr() for p in gb.polys]
    A, b = linear_eq_to_matrix(exprs, params)
    rank = int(A.rank())
    aug_rank = int(A.row_join(b).rank())
    if rank != 2 or aug_rank != rank:
        raise AssertionError(f"unexpected affine locus ranks: {rank}, {aug_rank}")
    solution_set = __import__("sympy").linsolve((A, b), *params)
    solution = next(iter(solution_set))
    free = sorted(set().union(*(x.free_symbols for x in solution)) & set(params), key=str)
    # Verify the complete parametrization, not merely one sample point.
    if len(free) != 7 or any(e.xreplace(dict(zip(params, solution))).expand() != 0 for e in exprs):
        raise AssertionError("affine parameterization failed")
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_AFFINE_THIRD_ORDER_COMPATIBILITY_LOCUS",
        "matching_mask": MASK,
        "candidate_internal_projective_direction": [1, 1, 1],
        "acceleration_parameter_count": len(params),
        "independent_third_order_equations": rank,
        "augmented_rank": aug_rank,
        "compatible_acceleration_locus_dimension": len(free),
        "codimension_in_second_order_acceleration_family": rank,
        "groebner_basis": [str(e) for e in exprs],
        "affine_parameterization": [str(e) for e in solution],
        "checks": {
            "all_equations_linear": all(__import__("sympy").Poly(e, *params, domain=QQ).total_degree() <= 1 for e in equations),
            "system_consistent": aug_rank == rank,
            "seven_free_parameters": len(free) == 7,
            "parametrization_satisfies_basis": all(e.xreplace(dict(zip(params, solution))).expand() == 0 for e in exprs),
            "all_24_hinges_used": len(records) == 24,
        },
        "interpretation": "The third-order-compatible accelerations form an exact affine 7-plane inside the 9-dimensional second-order acceleration family. This characterizes the third-order locus; it does not establish fourth-order compatibility or a finite motion."
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result

if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T334 affine-locus audit failed")
