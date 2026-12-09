"""Exact projected Green operator for FEEC codifferential source decompositions.

For SPD M and a full-column-rank coarse injection A, this module evaluates
H = M^{-1} - A(A.T M A)^{-1}A.T without forming M^{-1}. H is symmetric
positive semidefinite and gives the exact M-energy Gram of projected
codifferentials M^{-1}b.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import cho_factor, cho_solve


def projected_green_action(M, A, B):
    """Return H B, where H=M^-1-A(A.T M A)^-1 A.T.

    Dense reference implementation intended for small audits/tests. Large
    FEEC systems should use sparse factorizations and never form H explicitly.
    """
    M = np.asarray(M, dtype=float)
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    if M.ndim != 2 or M.shape[0] != M.shape[1]:
        raise ValueError("M must be square")
    if A.ndim != 2 or A.shape[0] != M.shape[0]:
        raise ValueError("A must have one row per degree-of-freedom")
    if B.ndim != 2 or B.shape[0] != M.shape[0]:
        raise ValueError("B must have one row per degree-of-freedom")
    if not np.allclose(M, M.T, atol=1e-12, rtol=1e-12):
        raise ValueError("M must be symmetric")
    if np.linalg.matrix_rank(A) != A.shape[1]:
        raise ValueError("A must have full column rank")
    mf = cho_factor(M, lower=True, check_finite=True)
    coarse = A.T @ M @ A
    cf = cho_factor(coarse, lower=True, check_finite=True)
    MinvB = cho_solve(mf, B)
    coarse_coeff = cho_solve(cf, A.T @ B)
    return MinvB - A @ coarse_coeff


def projected_source_gram(M, A, B):
    """Return B.T H B, the exact Gram of (Id-P_A)M^-1 B in metric M."""
    HB = projected_green_action(M, A, B)
    G = np.asarray(B.T @ HB, dtype=float)
    return (G + G.T) * 0.5


def source_interference(M, A, B_coarse, B_face):
    """Return exact source Gram blocks and their combined-energy identity."""
    Bc = np.asarray(B_coarse, dtype=float)
    Bf = np.asarray(B_face, dtype=float)
    Gcc = projected_source_gram(M, A, Bc)
    Gff = projected_source_gram(M, A, Bf)
    Gcf = np.asarray(Bc.T @ projected_green_action(M, A, Bf), dtype=float)
    cross = 2.0 * float(np.trace(Gcf))
    total = float(np.trace(Gcc) + np.trace(Gff) + cross)
    return {
        "G_coarse": Gcc,
        "G_face": Gff,
        "G_coarse_face": Gcf,
        "coarse_energy": float(np.trace(Gcc)),
        "face_energy": float(np.trace(Gff)),
        "twice_interference": cross,
        "combined_energy": total,
    }
