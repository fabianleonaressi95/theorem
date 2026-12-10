#!/usr/bin/env python3
"""Exact affine-group audit for the PSU/Anti-Twin Weitzenbock throat bridge.

Convention: an affine element (L, b) acts by x -> L x + b.
Only finite-dimensional algebra is certified; no physical seam is supplied.
"""
from __future__ import annotations

from typing import Iterable

Vector = tuple[float, ...]
Matrix = tuple[tuple[float, ...], ...]
Affine = tuple[Matrix, Vector]


def identity(n: int = 4) -> Matrix:
    return tuple(tuple(1.0 if i == j else 0.0 for j in range(n))
                 for i in range(n))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    if n == 0 or len(b) != n or any(len(row) != n for row in a + b):
        raise ValueError("matrices must be nonempty square matrices of equal size")
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(n))
                       for j in range(n)) for i in range(n))


def matvec(a: Matrix, x: Vector) -> Vector:
    if len(a) != len(x) or any(len(row) != len(x) for row in a):
        raise ValueError("matrix and vector dimensions do not match")
    return tuple(sum(a[i][j] * x[j] for j in range(len(x)))
                 for i in range(len(a)))


def add(x: Vector, y: Vector) -> Vector:
    if len(x) != len(y):
        raise ValueError("vector dimensions do not match")
    return tuple(a + b for a, b in zip(x, y))


def scale(c: float, x: Vector) -> Vector:
    return tuple(c * a for a in x)


def norm_inf(x: Vector) -> float:
    return max((abs(a) for a in x), default=0.0)


def compose(g: Affine, h: Affine) -> Affine:
    """Return g after h: (L,b)(M,c)=(LM,b+Lc)."""
    L, b = g
    M, c = h
    return matmul(L, M), add(b, matvec(L, c))


def inverse(g: Affine) -> Affine:
    """Inverse for an affine element with an invertible linear part."""
    L, b = g
    n = len(L)
    aug = [list(L[i]) + [1.0 if i == j else 0.0 for j in range(n)]
           for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(aug[row][col]))
        if abs(aug[pivot][col]) < 1e-14:
            raise ValueError("affine linear part must be invertible")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [v / p for v in aug[col]]
        for row in range(n):
            if row == col:
                continue
            q = aug[row][col]
            aug[row] = [aug[row][j] - q * aug[col][j]
                        for j in range(2 * n)]
    Linv = tuple(tuple(aug[i][n:]) for i in range(n))
    return Linv, scale(-1.0, matvec(Linv, b))


def loop_holonomy(edges: Iterable[Affine]) -> Affine:
    """Compose edge transports in traversal order."""
    out: Affine = (identity(), (0.0, 0.0, 0.0, 0.0))
    for edge in edges:
        out = compose(out, edge)
    return out


def affine_square(g: Affine) -> Affine:
    return compose(g, g)


def max_matrix_error(a: Matrix, b: Matrix) -> float:
    return max(abs(a[i][j] - b[i][j])
               for i in range(len(a)) for j in range(len(a)))


def audit() -> dict:
    I = identity()

    # Flat Lorentz loop with a nonzero translational closure defect.
    edge1 = (I, (1.0, 0.0, 0.0, 0.0))
    edge2 = (I, (0.0, 1.0, 0.0, 0.0))
    edge3 = (I, (0.0, 0.0, 0.0, 0.0))
    H = loop_holonomy((edge1, edge2, edge3))

    # A pure translation squares to translation by 2b.
    pure_translation = (I, (0.0, 1.0, 0.0, 0.0))
    pure_square = affine_square(pure_translation)

    # Involutive Lorentz part; b is in its -1 eigenspace.
    L2 = ((1.0, 0.0, 0.0, 0.0),
          (0.0, -1.0, 0.0, 0.0),
          (0.0, 0.0, -1.0, 0.0),
          (0.0, 0.0, 0.0, 1.0))
    seam = (L2, (0.0, 0.25, 0.0, 0.0))
    seam2 = affine_square(seam)
    roundtrip = compose(seam, inverse(seam))
    return {
        "flat_lorentz_holonomy_error": max_matrix_error(H[0], I),
        "flat_lorentz_nonzero_translation_norm_inf": norm_inf(H[1]),
        "pure_translation_square_translation_norm_inf": norm_inf(pure_square[1]),
        "nonzero_translation_involution_linear_error": max_matrix_error(seam2[0], I),
        "nonzero_translation_involution_shift_error": norm_inf(seam2[1]),
        "affine_inverse_roundtrip_linear_error": max_matrix_error(roundtrip[0], I),
        "affine_inverse_roundtrip_shift_error": norm_inf(roundtrip[1]),
        "status": "PASS",
        "scope": "exact affine composition identities evaluated on finite test elements; no physical throat seam inferred",
    }


if __name__ == "__main__":
    result = audit()
    assert result["flat_lorentz_holonomy_error"] < 1e-14
    assert result["flat_lorentz_nonzero_translation_norm_inf"] > 0
    assert result["pure_translation_square_translation_norm_inf"] > 0
    assert result["nonzero_translation_involution_linear_error"] < 1e-14
    assert result["nonzero_translation_involution_shift_error"] < 1e-14
    assert result["affine_inverse_roundtrip_linear_error"] < 1e-14
    assert result["affine_inverse_roundtrip_shift_error"] < 1e-14
    print("AFFINE_WEITZENBOCK_BRIDGE=PASS")
    for key, value in result.items():
        print(f"{key}={value}")
