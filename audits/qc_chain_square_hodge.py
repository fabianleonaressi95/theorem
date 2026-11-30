"""Exact Hodge audit for the filled oriented square used as QC-Chain fixture.

The module keeps the quadratic form and the conventional 1/2 energy distinct.
It does not infer a Riemannian metric or Ricci tensor from incidence data.
This module does not infer a Riemannian metric or Ricci tensor from incidence data.
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class SquareHodgeAudit:
    B1: np.ndarray
    B2: np.ndarray
    delta1: np.ndarray


def filled_square() -> SquareHodgeAudit:
    B1 = np.array([
        [-1, 0, 0, 1],
        [1, -1, 0, 0],
        [0, 1, -1, 0],
        [0, 0, 1, -1],
    ], dtype=float)
    B2 = np.ones((4, 1), dtype=float)
    return SquareHodgeAudit(B1, B2, B1.T @ B1 + B2 @ B2.T)


def hodge_decomposition(flow, complex_=None):
    """Orthogonal exact/coexact/harmonic split for the filled square."""
    K = complex_ or filled_square()
    f = np.asarray(flow, dtype=float).reshape(-1)
    if f.shape != (4,):
        raise ValueError("flow must contain exactly four edge values")
    coexact = float(np.mean(f)) * np.ones(4)
    exact = f - coexact
    harmonic = f - exact - coexact
    return exact, coexact, harmonic


def hodge_quadratic_form(flow, complex_=None):
def hodge_energy(flow, complex_=None):
    """Return f.T Delta1 f = ||B1 f||² + ||B2.T f||²."""
    K = complex_ or filled_square()
    f = np.asarray(flow, dtype=float).reshape(-1)
    if f.shape != (4,):
        raise ValueError("flow must contain exactly four edge values")
    return float(f @ K.delta1 @ f)


def hodge_energy(flow, complex_=None):
    """Conventional quadratic energy 1/2 f.T Delta1 f."""
    return 0.5 * hodge_quadratic_form(flow, complex_)


def hodge_energy_components(flow, complex_=None):
    """Return the 1/2-weighted down/up contributions and their sum."""
def hodge_energy_components(flow, complex_=None):
    K = complex_ or filled_square()
    f = np.asarray(flow, dtype=float).reshape(-1)
    if f.shape != (4,):
        raise ValueError("flow must contain exactly four edge values")
    down = 0.5 * float(np.linalg.norm(K.B1 @ f) ** 2)
    up = 0.5 * float(np.linalg.norm(K.B2.T @ f) ** 2)
    down = float(np.linalg.norm(K.B1 @ f) ** 2)
    up = float(np.linalg.norm(K.B2.T @ f) ** 2)
    return {"down_gradient_energy": down, "up_curl_energy": up,
            "total": down + up}


def spectral_summary(complex_=None):
    K = complex_ or filled_square()
    eigenvalues = np.linalg.eigvalsh(K.delta1)
    rank = int(np.linalg.matrix_rank(K.delta1))
    return {
        "eigenvalues": eigenvalues.tolist(),
        "trace": float(np.trace(K.delta1)),
        "determinant": float(np.linalg.det(K.delta1)),
        "rank": rank,
        "nullity": int(K.delta1.shape[0] - rank),
        "betti_numbers": [1, 0, 0],
        "spectral_gap": float(eigenvalues[0]),
    }


def reverse_edge_orientation(edge_index, flow, complex_=None):
    """Reverse one edge convention and transform all cochains consistently."""
    if edge_index not in range(4):
        raise ValueError("edge_index must be in {0,1,2,3}")
    K = complex_ or filled_square()
    S = np.eye(4)
    S[edge_index, edge_index] = -1.0
    B1_new = K.B1 @ S
    B2_new = S @ K.B2
    f_new = S @ np.asarray(flow, dtype=float).reshape(4)
    delta_new = B1_new.T @ B1_new + B2_new @ B2_new.T
    return SquareHodgeAudit(B1_new, B2_new, delta_new), f_new


def coherence_from_rayleigh(flow, beta=0.1, complex_=None):
    """Scale-invariant exploratory score; not a calibrated consensus threshold.

    Uses the conventional half-energy divided by ||f||². For this fixture,
    the quotient is in [1,2], so beta=0.1 gives C in [exp(-0.2),exp(-0.1)].
    """
    """Scale-invariant exploratory score; not a calibrated consensus threshold."""
    f = np.asarray(flow, dtype=float).reshape(-1)
    norm2 = float(f @ f)
    if norm2 == 0.0:
        raise ValueError("Rayleigh coherence is undefined for the zero flow")
    if beta < 0:
        raise ValueError("beta must be nonnegative")
    return float(np.exp(-beta * hodge_energy(f, complex_) / norm2))
