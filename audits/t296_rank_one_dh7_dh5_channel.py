"""Reusable exact diagnostics for a period-7 / period-5 intertwiner pair.

This module computes common eigenspace multiplicities for diagonalizable
matrices over a SymPy-supported exact field. It does not contain or fabricate
the T278 matrices; callers must supply the actual matrices.
"""
from __future__ import annotations

import sympy as sp


def exact_eigenspace_data(matrix: sp.Matrix, eigenvalue=sp.Integer(1)):
    """Return characteristic polynomial, diagonalizability flag, and nullity."""
    matrix = sp.Matrix(matrix)
    if matrix.rows != matrix.cols:
        raise ValueError("matrix must be square")
    lam = sp.sympify(eigenvalue)
    nullity = len((matrix - lam * sp.eye(matrix.rows)).nullspace())
    charpoly = sp.factor(matrix.charpoly().as_expr())
    # SymPy's exact diagonalizability check is field-sensitive; document result.
    diagonalizable = matrix.is_diagonalizable()
    return {
        "dimension": matrix.rows,
        "characteristic_polynomial": charpoly,
        "eigenspace_dimension": nullity,
        "diagonalizable_over_sympy_field": bool(diagonalizable),
    }


def intertwiner_dimension_from_eigenspaces(dim_a: int, dim_b: int) -> int:
    """Dimension of Hom(E_B(λ), E_A(λ)) for one common eigenvalue."""
    if dim_a < 0 or dim_b < 0:
        raise ValueError("eigenspace dimensions must be nonnegative")
    return dim_a * dim_b


def rank_one_forced_by_all_maps(dim_a: int, dim_b: int) -> bool:
    """Whether every linear map E_B -> E_A has rank <= 1."""
    if dim_a < 0 or dim_b < 0:
        raise ValueError("eigenspace dimensions must be nonnegative")
    return min(dim_a, dim_b) <= 1


def summarize_common_channel(a: sp.Matrix, b: sp.Matrix, eigenvalue=sp.Integer(1)):
    """Summarize the common λ-channel under the diagonalizable hypothesis."""
    da = exact_eigenspace_data(a, eigenvalue)
    db = exact_eigenspace_data(b, eigenvalue)
    common_dim = intertwiner_dimension_from_eigenspaces(
        da["eigenspace_dimension"], db["eigenspace_dimension"]
    )
    return {
        "A": da,
        "B": db,
        "intertwiner_dimension_at_eigenvalue": common_dim,
        "all_intertwiners_rank_at_most_one": rank_one_forced_by_all_maps(
            da["eigenspace_dimension"], db["eigenspace_dimension"]
        ),
        "conditional_on_diagonalizability": (
            da["diagonalizable_over_sympy_field"]
            and db["diagonalizable_over_sympy_field"]
        ),
    }
