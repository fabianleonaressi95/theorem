"""Exact Schur-complement propagator and fiber measure on the Q6->D5 quotient.

The Wilson/Bessel weight on integer edge fluxes has the large-beta Gaussian
approximation  prod_e I_|f_e|(beta)/I_0(beta) ~ exp(-||f||^2/(2 beta)).
On the rank-129 integer cycle lattice a (with edge flux f = a @ cycles)
this is the quadratic form  a^T M a,  M = cycles @ cycles.T  (129x129).

The five-mode quotient coordinate is q = a @ P with P = mode_map (129x5).
The Gaussian fiber sum over {a : aP = q} is dominated by the minimum
  min_a a^T M a  s.t. aP = q   =   q^T S^{-1} q,   S = P^T M^{-1} P,
with fluctuation factor  (2 pi beta)^62 / sqrt(det(M|_F))  where F is the
rank-124 integer kernel and M|_F its restriction.

This audit computes, over Q/Z:
  * S = P^T M^{-1} P  (exact; observed S = 32 (I + U_5));
  * a saturated Z-basis of the kernel via column-style HNF tracking;
  * det(M), det(B M B^T), det(B B^T), det(P^T P)  and the lattice identity
        det(M) = det(B M B^T) * det(S^{-1}) * covol^2(im P);
  * the fiber fluctuation determinant det(B M B^T).
"""
from __future__ import annotations

import math
import numpy as np
import sympy as sp

from src.rgs_q6_d5_integer_fiber_quotient import (
    build_q6_d5_rational_integer_quotient,
)


def _integer_mode_map(mode_map):
    """Clear denominators column-wise -> integer 129x5 matrix P_int."""
    cols = []
    for j in range(mode_map.cols):
        den = sp.ilcm(*[int(x.q) for x in mode_map[:, j]])
        cols.append([int(x * den) for x in mode_map[:, j]])
    return sp.Matrix.hstack(*[sp.Matrix(c) for c in cols])


def _kernel_basis_z(A):
    """Saturated Z-basis of {x in Z^n : A x = 0} for A of full row rank.

    Row-reduce M = A.T (n x m) tracking the unimodular transform U;
    rows of U below the m pivots span ker_Z(A).
    """
    M = [[int(x) for x in row] for row in A.T.tolist()]
    n, m = len(M), len(M[0])
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    pr = 0
    for c in range(m):
        while True:
            cand = [i for i in range(pr, n) if M[i][c] != 0]
            if not cand:
                break
            p = min(cand, key=lambda i: abs(M[i][c]))
            if p != pr:
                M[pr], M[p] = M[p], M[pr]
                U[pr], U[p] = U[p], U[pr]
            for i in range(pr + 1, n):
                if M[i][c] != 0:
                    qq = M[i][c] // M[pr][c]
                    if qq:
                        M[i] = [x - qq * y for x, y in zip(M[i], M[pr])]
                        U[i] = [x - qq * y for x, y in zip(U[i], U[pr])]
            if all(M[i][c] == 0 for i in range(pr + 1, n)):
                break
        pr += 1
    return [row for row in U[pr:] if any(x != 0 for x in row)]


def build_q6_d5_schur_propagator():
    """Exact quotient propagator, kernel basis and lattice determinants."""
    q = build_q6_d5_rational_integer_quotient()
    cycles = sp.Matrix(q["cycles"].tolist())          # 129 x 192
    P = q["mode_map_rational"]                        # 129 x 5 rational
    M = cycles * cycles.T                             # 129 x 129 integer

    # S = P^T M^{-1} P via exact rational solve  M X = P
    X = M.LUsolve(P)
    S = P.T * X                                       # 5 x 5 rational

    P_int = _integer_mode_map(P)                      # 129 x 5 integer
    A = P_int.T                                       # 5 x 129
    B_rows = _kernel_basis_z(A)                       # expect 124 rows
    B = sp.Matrix(B_rows)                             # 124 x 129

    rank_B = B.rank()
    gram_fiber = B * M * B.T                          # 124 x 124 integer
    gram_euclid = B * B.T                             # 124 x 124 integer

    det_M = M.det()
    det_fiber_M = gram_fiber.det()
    det_fiber_E = gram_euclid.det()
    # covol^2(im_Z P) for the *rational* mode map: with saturated kernel
    # basis B,  covol^2 = det(P^T P) / det(B B^T)  (P^T P is the 5x5 Gram
    # of the columns of P; verified on test cases).
    det_quot_E = (P.T * P).det()                      # rational
    det_S = S.det()

    covol2_image = sp.Rational(det_quot_E) / det_fiber_E
    # same quantity for the denominator-cleared integer model P_int
    det_quot_E_int = (P_int.T * P_int).det()
    covol2_image_int = sp.Rational(det_quot_E_int) / det_fiber_E

    # Master lattice identity (F saturated, M SPD):
    #   det(M) = det(M|_F) * covol_M^2(pi_M Z^129)
    #   covol_M^2(pi_M) = det(S^{-1}) * covol_E^2(im P)
    lhs = sp.Integer(det_M)
    rhs = sp.Integer(det_fiber_M) * sp.Rational(1, det_S) * covol2_image
    identity_holds = sp.simplify(lhs - rhs) == 0

    checks = {
        "kernel_basis_rows_124": B.rows == 124,
        "kernel_basis_rank_124": rank_B == 124,
        "kernel_basis_in_integer_kernel": B * P_int == sp.zeros(B.rows, P_int.cols),
        "S_is_32_times_I_plus_U": S == 32 * (
            sp.eye(5) + sp.ones(5)
        ),
        "trace_S_is_320": sp.trace(S) == 320,
        "det_S_is_2^26_3": det_S == 2**26 * 3,
        "S_inverse_trace_is_25_192": sp.trace(S.inv()) == sp.Rational(25, 192),
        "master_lattice_identity": bool(identity_holds),
    }
    return {
        "audit": "Q6_D5_SCHUR_PROPAGATOR_AND_FIBER_MEASURE",
        "schur_complement": {
            "definition": "S = P^T (cycles cycles^T)^{-1} P,  P = mode_map (129x5)",
            "matrix": S.tolist(),
            "closed_form": "S = 32 (I_5 + U_5),  U_5 = all-ones",
            "eigenvalues": {"32": 4, "192": 1},
            "trace": int(sp.trace(S)),
            "determinant": int(det_S),
            "inverse_trace": str(sp.trace(S.inv())),
            "inverse_eigenvalues": {"1/32": 4, "1/192": 1},
        },
        "kernel_lattice": {
            "rank": int(B.rows),
            "saturated_basis": "column-style HNF of P_int^T with transform tracking",
            "gram_M_determinant": str(det_fiber_M),
            "gram_Euclidean_determinant": str(det_fiber_E),
            "note": "det(B M B^T) is the fiber fluctuation determinant",
        },
        "quotient_lattice": {
            "image_covolume_squared": str(covol2_image),
            "det_quotient_gram": str(det_quot_E),
        },
        "full_cycle_lattice": {"det_Gram_M": str(det_M)},
        "fluctuation_factor": {
            "gaussian_fiber_integral": (
                "(2 pi beta)^62 / sqrt(det(B M B^T))  per unit cell of F"
            ),
            "det_BMBt_bits": int(det_fiber_M).bit_length(),
        },
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "scope": {
            "established": [
                "exact Schur complement S = 32(I+U) on the five-mode quotient",
                "saturated rank-124 kernel basis and exact Gram determinants",
                "exact lattice identity det(M)=det(M|_F) det(S^-1) covol^2(im P)",
            ],
            "open": [
                "identification of det(BMB^T)^{-1/2} with a classical domain "
                "measure (Lie-ball/Bergman) — no map proved",
                "derivation of g_eff and alpha; beta normalization unfixed",
                "exact (non-Gaussian) Bessel fiber sum remains the rank-124 "
                "enumeration problem of issue #84",
            ],
        },
    }


def build_q6_plaquette_schur_complement():
    """Schur complement for the plaquette (Maxwell) quadratic form.

    Edge-norm (Wilson-Gaussian) weight uses Gram M = cycles cycles^T.
    The plaquette-Maxwell weight exp(-A^T K A / 2 beta) with
    K = D1^T D1 (the Q6 Maxwell kernel, see src/q6_maxwell_kernel.py)
    uses Gram M_K = cycles K cycles^T on the same cycle coordinates.
    Both fiber integrals share the mode map P = mode_map.

    Result (exact): S_K = S / 12, i.e. the plaquette quotient precision
    is exactly 12 times the edge-norm precision — the factor being the
    top Hodge eigenvalue. Runtime ~2 min (exact rational LU solve).
    """
    from src.q6_maxwell_kernel import build_q6_maxwell_kernel

    q = build_q6_d5_rational_integer_quotient()
    cycles = sp.Matrix(q["cycles"].tolist())          # 129 x 192
    P = q["mode_map_rational"]                        # 129 x 5 rational
    d = build_q6_maxwell_kernel()
    K = sp.Matrix(np.asarray(d["K"], dtype=np.int64).tolist())  # 192 x 192
    M_K = cycles * K * cycles.T                       # 129 x 129 integer
    S_K = P.T * M_K.LUsolve(P)                        # 5 x 5 rational
    S_edge = P.T * (cycles * cycles.T).LUsolve(P)     # reuse: = 32(I+U)
    # Explicit block-Gaussian integration over the 124-dimensional fiber.
    # N is a saturated integer basis of ker(P^T); Q is a right inverse:
    # P^T Q = I. In a = Q q + N z, integrate z by a Schur complement.
    P_int = _integer_mode_map(P)
    N = sp.Matrix(_kernel_basis_z(P_int.T)).T       # 129 x 124
    Q = P * (P.T * P).inv()                         # 129 x 5
    assert P.T * Q == sp.eye(5)
    assert P.T * N == sp.zeros(5, 124)
    Gqq = Q.T * M_K * Q
    Gqz = Q.T * M_K * N
    Gzz = N.T * M_K * N
    schur_precision = Gqq - Gqz * Gzz.LUsolve(Gqz.T)
    direct_precision = S_K.inv()
    block_schur_matches_direct = (
        sp.simplify(schur_precision - direct_precision) == sp.zeros(5, 5)
    )

    # Q is orthogonal to N, hence |det[Q N]|^2 is exactly this rational.
    jacobian_squared = sp.factor((N.T * N).det() / (P.T * P).det())
    fiber_precision_det = Gzz.det()
    gaussian_prefactor_squared = sp.factor(
        jacobian_squared / fiber_precision_det
    )

    return {
        "audit": "Q6_D5_PLAQUETTE_SCHUR_COMPLEMENT",
        "S_plaquette": S_K,
        "S_edge": S_edge,
        "difference_12SK_minus_Sedge": sp.simplify(S_K * 12 - S_edge),
        "is_exactly_S_over_12": sp.simplify(S_K * 12 - S_edge) == sp.zeros(5, 5),
        "block_schur_precision": schur_precision,
        "direct_precision": direct_precision,
        "block_schur_matches_direct": block_schur_matches_direct,
        "fiber_precision_det": fiber_precision_det,
        "coordinate_jacobian_squared": jacobian_squared,
        "gaussian_fiber_prefactor_squared": gaussian_prefactor_squared,
        "trace_S_plaquette": sp.trace(S_K),
        "det_S_plaquette": S_K.det(),
        "eigenvalues_numeric": np.linalg.eigvalsh(
            np.array(S_K.tolist(), dtype=float)
        ).tolist(),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(build_q6_d5_schur_propagator(), indent=2, default=str))
