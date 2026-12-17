"""Sheaf curvature and Bochner--Weitzenboeck diagnostics for Q6.

Two complementary, clearly-separated objects:

1. CONNECTION CURVATURE (holonomy).  For a sheaf whose edge
   restrictions are invertible, the transport of a stalk vector from
   vertex u to adjacent vertex v along edge e=(u,v) is
   T_{u->v} = B_e^{-1} A_e  (from delta_e x = A_e x_u - B_e x_v).
   For the learned diagonal restrictions of
   src.q6_learned_binocular_sheaf these are positive diagonal
   matrices -- NOT orthogonal, so "parallel transport" here is a
   sheaf/gauge transport, not a metric connection.  The holonomy
   around each of the 240 Q6 squares is the ordered product of edge
   transports; curvature_energy measures ||H_f - I||_F.

   For orthogonal-transport sheaves (src.q6_sheaf_vision) the
   existing Q6BinocularSheaf.square_holonomy / curvature_energy
   apply unchanged -- this module does not duplicate them.

2. OPERATOR DECOMPOSITION.  block_bochner_weitzenboeck (Guadagnuolo
   et al., arXiv:2610.28455) splits any symmetric block operator
   A = B + F exactly, with B having off-diagonal blocks of A and
   PSD diagonal correction blocks sum_j sqrt(A_ij A_ij^T), and F
   block-diagonal.  Applied to L_F = delta^T delta it yields a
   "Bochner" part (connection-like, off-diagonal) and a
   "Forman" part (block-diagonal).  The decomposition is an exact
   operator identity (EXACT_CERTIFICATE); interpreting F as
   curvature is NUMERIC/OPEN, not proved.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.q6_learned_binocular_sheaf import LearnedEdgeRestrictions
from src.q6_sheaf_vision import q6_edges, q6_squares
from src.q6_weitzenbock import block_bochner_weitzenboeck


@dataclass(frozen=True)
class SheafCurvatureReport:
    n_faces: int
    mean_holonomy_fro_dev: float
    max_holonomy_fro_dev: float
    mean_holonomy_det_dev: float
    transport_scale_mean: float
    transport_scale_std: float


def edge_transports(params: LearnedEdgeRestrictions) -> dict:
    """T_{u->v} = diag(b_e / a_e) per oriented edge (u,v), u<v bit."""
    out = {}
    for e, (u, v, _k) in enumerate(q6_edges()):
        a = params.left_scales[e]
        b = params.right_scales[e]
        out[(u, v)] = np.diag(b / a)
    return out


def transport_between(transports: dict, source: int, target: int):
    """2x2 transport matrix from source stalk to target stalk.

    transports keys are the oriented q6_edges pairs (u,v); T maps
    u-stalk vectors to v-stalk vectors, so the reverse direction uses
    T^{-1}.
    """
    if source == target:
        return np.eye(2)
    key = None
    for (u, v) in transports:
        if {u, v} == {source, target}:
            key = (u, v)
            break
    if key is None:
        raise ValueError("no edge transport for vertex pair")
    u, v = key
    T = transports[key]
    if source == u and target == v:
        return T
    return np.linalg.inv(T)


def square_holonomy(transports: dict, face) -> np.ndarray:
    """Ordered holonomy around a 4-cycle (v0->v1->v2->v3->v0)."""
    v0, v1, v2, v3 = face
    H = (transport_between(transports, v3, v0)
         @ transport_between(transports, v2, v3)
         @ transport_between(transports, v1, v2)
         @ transport_between(transports, v0, v1))
    return H


def curvature_report(params: LearnedEdgeRestrictions) -> SheafCurvatureReport:
    """Holonomy statistics over all 240 Q6 squares (NUMERIC)."""
    transports = edge_transports(params)
    devs, dets = [], []
    scales = [float(np.mean(np.diag(T))) for T in transports.values()]
    for face in q6_squares():
        H = square_holonomy(transports, face)
        devs.append(float(np.linalg.norm(H - np.eye(2), ord="fro")))
        dets.append(abs(float(np.linalg.det(H))) - 1.0)
    return SheafCurvatureReport(
        n_faces=len(q6_squares()),
        mean_holonomy_fro_dev=float(np.mean(devs)),
        max_holonomy_fro_dev=float(np.max(devs)),
        mean_holonomy_det_dev=float(np.mean(dets)),
        transport_scale_mean=float(np.mean(scales)),
        transport_scale_std=float(np.std(scales)))


def laplacian_spectral_summary(L: np.ndarray) -> dict:
    """Eigenvalue summary of a sheaf Laplacian (NUMERIC)."""
    w = np.linalg.eigvalsh(0.5 * (L + L.T))
    return {"lambda_min": float(w[0]), "lambda_max": float(w[-1]),
            "n_negative": int((w < -1e-10).sum())}


def bochner_forman_split(L: np.ndarray, block_size: int = 2) -> dict:
    """Exact A = B + F decomposition via block_bochner_weitzenboeck.

    Returns the reconstruction error (should be ~0: EXACT identity),
    spectral summaries of A, B, F, and Frobenius norms of F blocks.
    Interpretation of B/F as connection/curvature is OPEN.
    """
    dec = block_bochner_weitzenboeck(L, block_size=block_size)
    return {
        "reconstruction_error_fro": dec.reconstruction_error,
        "bochner_min_eigenvalue": dec.bochner_min_eigenvalue,
        "operator": laplacian_spectral_summary(dec.operator),
        "bochner": laplacian_spectral_summary(dec.bochner),
        "forman": laplacian_spectral_summary(dec.forman),
        "forman_block_fro_mean": float(np.mean(
            [np.linalg.norm(b, ord="fro")
             for b in dec.forman_blocks])),
        "forman_block_fro_max": float(np.max(
            [np.linalg.norm(b, ord="fro")
             for b in dec.forman_blocks])),
    }
