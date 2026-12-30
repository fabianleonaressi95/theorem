#!/usr/bin/env python3
"""Floating-point spherical-harmonic sampling audit for the Q6 -> S^2 map.

Requires NumPy and SciPy. The antipodal rank bound is exact mathematics;
this script reports numerical SVD diagnostics only.
"""
from itertools import product
import numpy as np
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

U = np.array([image(s) for s in SIGNS])
U /= np.linalg.norm(U, axis=1)[:, None]
theta = np.arccos(np.clip(U[:, 2], -1.0, 1.0))
phi = np.mod(np.arctan2(U[:, 1], U[:, 0]), 2.0 * np.pi)

def harmonic_matrix(max_degree, parity=None):
    columns = []
    for ell in range(max_degree + 1):
        if parity is not None and ell % 2 != parity:
            continue
        for m in range(-ell, ell + 1):
            columns.append(sph_harm_y(ell, m, theta, phi))
    return np.column_stack(columns)

def diagnostics(matrix):
    singular_values = np.linalg.svd(matrix, compute_uv=False)
    threshold = (
        singular_values[0] * max(matrix.shape) * np.finfo(float).eps
    )
    rank = int(np.count_nonzero(singular_values > threshold))
    condition = (
        float(singular_values[0] / singular_values[-1])
        if singular_values[-1] > 0 else float("inf")
    )
    return rank, condition, singular_values

for degree in range(8):
    matrix = harmonic_matrix(degree)
    rank, condition, _ = diagnostics(matrix)
    print(
        f"N={degree}: shape={matrix.shape}, numerical_rank={rank}, "
        f"condition={condition:.8g}"
    )

# At N=7, antipodal pairs allow a parity-block check on 32 representatives.
for parity in (0, 1):
    block = harmonic_matrix(7, parity=parity)[:32, :]
    rank, condition, _ = diagnostics(block)
    print(
        f"parity={'even' if parity == 0 else 'odd'}: "
        f"shape={block.shape}, numerical_rank={rank}, "
        f"condition={condition:.8g}"
    )
