#!/usr/bin/env python3
"""LP feasibility audit for positive antipodal spherical quadrature.

Tests whether the 32 fixed antipodal axes from the explicit Q6 -> S2 map
admit strictly positive axis weights exact on even spherical harmonics up
to degree L=0,2,4,6. The LP uses double precision; infeasibility is a
NUMERIC diagnostic, not an exact Farkas certificate.
"""
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.special import sph_harm_y

SIGNS = list(product((-1, 1), repeat=6))
COLUMNS = np.array([
    (1, -2, 1), (-1, -2, -1), (-3, 0, -3),
    (-2, 1, 1), (1, 1, 1), (-3, -1, 3),
], dtype=float)

def image(s):
    return np.asarray(s, dtype=float) @ COLUMNS

# One representative from each complement pair: exactly 32 unoriented axes.
REPRESENTATIVES = [s for s in SIGNS if s[0] == -1]
V = np.array([image(s) for s in REPRESENTATIVES])
P = V / np.linalg.norm(V, axis=1)[:, None]
theta = np.arccos(np.clip(P[:, 2], -1.0, 1.0))
phi = np.mod(np.arctan2(P[:, 1], P[:, 0]), 2.0 * np.pi)

def moment_system(max_degree):
    harmonics = []
    for ell in range(0, max_degree + 1, 2):
        for m in range(-ell, ell + 1):
            harmonics.append(sph_harm_y(ell, m, theta, phi))
    values = np.column_stack(harmonics)
    target = np.zeros(values.shape[1], dtype=complex)
    target[0] = np.sqrt(4.0 * np.pi)
    # Real form of the complex moment equations.
    matrix = np.vstack((values.real.T, values.imag.T))
    rhs = np.concatenate((target.real, target.imag))
    return matrix, rhs

print("32 antipodal axes; positive weight means one positive mass per axis.")
for degree in (0, 2, 4, 6):
    A, b = moment_system(degree)
    result = linprog(
        c=np.zeros(32),
        A_eq=A,
        b_eq=b,
        bounds=[(1e-10, None)] * 32,
        method="highs",
    )
    print(
        f"degree <= {degree}: feasible={result.success}; "
        f"moment_rank={np.linalg.matrix_rank(A)}"
    )
    if result.success:
        residual = np.linalg.norm(A @ result.x - b, ord=np.inf)
        print(
            f"  min_weight={result.x.min():.12g}; "
            f"max_weight={result.x.max():.12g}; "
            f"sum={result.x.sum():.12g}; "
            f"residual_inf={residual:.3e}"
        )
    else:
        print(f"  solver_status={result.status}: {result.message}")

# For degree <=4, compute a numerical Farkas separator:
# A.T @ y >= 0 while b.T @ y = -1. If validated exactly, this would
# certify that no nonnegative weights can satisfy the moment equations.
A4, b4 = moment_system(4)
witness = linprog(
    c=np.zeros(A4.shape[0]),
    A_ub=-A4.T,
    b_ub=np.zeros(32),
    A_eq=b4[None, :],
    b_eq=np.array([-1.0]),
    bounds=[(None, None)] * A4.shape[0],
    method="highs",
)
print(f"degree <=4 numerical Farkas witness found={witness.success}")
if witness.success:
    y = witness.x
    dual_values = A4.T @ y
    print(
        f"  min(A.T@y)={dual_values.min():.3e}; "
        f"b.T@y={b4 @ y:.16g}; "
        f"||y||_2={np.linalg.norm(y):.12g}"
    )
    print("  witness coefficients (real/imag harmonic moment rows):")
    print("  " + ", ".join(f"{v:.12g}" for v in y))
