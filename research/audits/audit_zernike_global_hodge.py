#!/usr/bin/env python3
"""Exact global Hodge operators on the two-hemisphere matched polynomial complex.

All coefficient arithmetic is in Q(log(2)); trace constraints and differentials
remain rational. The metric masses are assembled chartwise and pulled back to
the exact nullspace bases of the equatorial trace constraints.
"""
from research.audits.audit_zernike_equatorial_gluing import (
    global_complex, block_diag, nullspace_basis,
    paired_constraint, trace_rows_for_scalar,
    trace_rows_for_tangential_oneforms,
)
from research.audits.audit_zernike_polynomial_derham import mass_matrices, monomials
from research.audits.audit_zernike_hodge_laplacians import (
    ZERO, lift_matrix, mmul, mtranspose, madd, solve, assert_matrix_equal,
)


def block_metric(M):
    return block_diag(M, M)


def pullback_mass(B, M):
    return mmul(mmul(mtranspose(B), M), B)


def exact_global_hodge(n=2):
    (B0raw, B1raw), (D0raw, D1raw), _ = global_complex(n)
    _, (M0raw, M1raw, M2raw), _ = mass_matrices(n)

    # The southern top-form coefficient has already been converted to the
    # common global orientation in D1. The L2 inner product is orientation-free,
    # so its mass block is the ordinary positive chartwise direct sum.
    M0 = pullback_mass(lift_matrix(B0raw), block_metric(lift_matrix(M0raw, True)))
    M1 = pullback_mass(lift_matrix(B1raw), block_metric(lift_matrix(M1raw)))
    M2 = block_metric(lift_matrix(M2raw))
    D0, D1 = lift_matrix(D0raw), lift_matrix(D1raw)

    D0star = solve(M0, mmul(mtranspose(D0), M1))
    D1star = solve(M1, mmul(mtranspose(D1), M2))
    L0 = mmul(D0star, D0)
    L1 = madd(mmul(D0, D0star), mmul(D1star, D1))
    L2 = mmul(D1, D1star)

    assert_matrix_equal(mmul(M0, D0star), mmul(mtranspose(D0), M1))
    assert_matrix_equal(mmul(M1, D1star), mmul(mtranspose(D1), M2))
    for M, L in ((M0,L0),(M1,L1),(M2,L2)):
        assert_matrix_equal(mmul(M,L), mtranspose(mmul(M,L)))

    # The global constant scalar and the globally oriented constant area form
    # are represented by unit coefficients on both chart blocks.
    c0free = [j for j in range(len(B0raw)) if any(B0raw[j][k] for k in range(len(B0raw[0])))]
    # Recover free-coordinate indices from the same exact trace nullspace.
    T0 = paired_constraint(trace_rows_for_scalar(n))
    _, free0 = nullspace_basis(T0)
    c0 = [ZERO for _ in free0]
    for j, ambient in enumerate(free0):
        c0[j] = lift_matrix([[1]])[0][0] if all(B0raw[ambient][k] == 1 for k in range(len(B0raw[0]))) else ZERO
    # A robust constant vector is obtained by reading its free ambient entries.
    for j, ambient in enumerate(free0):
        c0[j] = lift_matrix([[1 if ambient in (0, len(monomials(n))) else 0]])[0][0]
    assert all(x == ZERO for row in mmul(L0, [[x] for x in c0]) for x in row)

    area = [[ZERO],[ZERO]]
    area[0][0] = area[1][0] = lift_matrix([[1]])[0][0]
    assert all(x == ZERO for row in mmul(D1star, area) for x in row)
    return (M0,M1,M2), (D0star,D1star), (L0,L1,L2)


def audit_global_hodge_n2():
    masses, adjoints, laps = exact_global_hodge(2)
    assert [len(x) for x in laps] == [7,7,2]
    return sum(len(x) for x in laps)


if __name__ == "__main__":
    print("PASS exact global Q(log(2)) mass pullbacks and metric adjoints:",
          audit_global_hodge_n2())
    print("PASS exact Riesz identities and mass-weighted symmetry.")
    print("PASS constant scalar and global area-form harmonic representatives.")
    print("LIMIT: N=2 only; no higher-order elliptic-domain or spectral-convergence theorem.")
