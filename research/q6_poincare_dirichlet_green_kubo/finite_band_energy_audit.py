#!/usr/bin/env python3
"""Numerical finite-band comparison of Q6 and spherical Dirichlet forms.

Requires NumPy and SciPy (with scipy.special.sph_harm_y).
The reported generalized eigenvalue bounds are floating-point diagnostics,
not interval or exact certificates.
"""
from itertools import product
import numpy as np
from scipy.linalg import eigh
from scipy.special import sph_harm_y

SIGNS = list(product((-1, 1), repeat=6))
COLUMNS = (
    (1, -2, 1), (-1, -2, -1), (-3, 0, -3),
    (-2, 1, 1), (1, 1, 1), (-3, -1, 3),
)

def image(s):
    return np.array([
        sum(s[i] * COLUMNS[i][j] for i in range(6))
        for j in range(3)
    ], dtype=float)

V = np.array([image(s) for s in SIGNS])
assert V.shape == (64, 3)
assert np.all(np.linalg.norm(V, axis=1) > 0)
U = V / np.linalg.norm(V, axis=1)[:, None]
theta = np.arccos(np.clip(U[:, 2], -1.0, 1.0))
phi = np.mod(np.arctan2(U[:, 1], U[:, 0]), 2.0 * np.pi)

# Orthonormal complex spherical harmonics for area measure on the unit S^2.
columns = []
degrees = []
for ell in range(7):
    for m in range(-ell, ell + 1):
        columns.append(sph_harm_y(ell, m, theta, phi))
        degrees.append(ell)
Y = np.column_stack(columns)
assert Y.shape == (64, 49)
assert np.linalg.matrix_rank(Y) == 49

# Combinatorial graph Laplacian L = 6I - A(Q6), with each edge
# represented once in the quadratic form f* L f.
L = np.zeros((64, 64), dtype=float)
for i, s in enumerate(SIGNS):
    for j, t in enumerate(SIGNS):
        if sum(a != b for a, b in zip(s, t)) == 1:
            L[i, i] += 1.0
            L[i, j] -= 1.0
assert np.allclose(np.diag(L), 6.0)
assert np.allclose(L.sum(axis=1), 0.0)

K = Y.conj().T @ L @ Y
K = (K + K.conj().T) / 2.0
D = np.diag([ell * (ell + 1) for ell in degrees]).astype(float)

# Remove the degree-zero (constant) coefficient. D is positive definite
# on the remaining 48-dimensional coefficient space.
K0 = K[1:, 1:]
D0 = D[1:, 1:]
generalized = eigh(K0, D0, eigvals_only=True)
assert generalized[0] > 0.0
assert np.all(np.isfinite(generalized))

print("PASS: evaluation matrix has numerical rank 49 (64 x 49).")
print("PASS: restricted graph form is numerically positive definite.")
print("Convention: unweighted Q6 edge energy; spherical area measure;")
print("            orthonormal complex spherical harmonics.")
print(f"lambda_min(K,D) = {generalized[0]:.16g}")
print(f"lambda_max(K,D) = {generalized[-1]:.16g}")
print(f"condition ratio  = {generalized[-1] / generalized[0]:.16g}")
print("These are floating-point estimates, not rigorous enclosures.")
