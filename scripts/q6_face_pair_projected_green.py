"""Matrix-free-action reference for projected-Green face-pair decompositions."""
from __future__ import annotations

import numpy as np


def projected_green_action(mass, coarse_injection, sources):
    """Return H @ sources without explicitly forming H or inverting mass.

    H = M^{-1} - A (A.T M A)^{-1} A.T.
    M must be SPD and A must have full column rank.
    """
    mass = np.asarray(mass, dtype=float)
    a = np.asarray(coarse_injection, dtype=float)
    b = np.asarray(sources, dtype=float)
    if mass.ndim != 2 or mass.shape[0] != mass.shape[1]:
        raise ValueError("mass must be square")
    if a.ndim != 2 or a.shape[0] != mass.shape[0]:
        raise ValueError("coarse_injection has incompatible shape")
    if b.ndim == 1:
        b = b[:, None]
    if b.ndim != 2 or b.shape[0] != mass.shape[0]:
        raise ValueError("sources has incompatible shape")

    coarse_gram = a.T @ mass @ a
    fine_green_b = np.linalg.solve(mass, b)
    coarse_coordinates = np.linalg.solve(coarse_gram, a.T @ b)
    return fine_green_b - a @ coarse_coordinates


def face_pair_green_decomposition(mass, coarse_injection, face_sources):
    """Compute face-pair Gram and its fine/coarse pieces.

    face_sources has shape (n_dofs, n_faces, n_source_columns).
    Returns K, K_fine, K_coarse_subtraction; each has shape (n_faces,n_faces)
    and entries are Frobenius pairings, i.e. traces over source columns.
    """
    blocks = np.asarray(face_sources, dtype=float)
    if blocks.ndim != 3:
        raise ValueError("face_sources must have shape (n_dofs, n_faces, n_columns)")
    n_dofs, n_faces, n_columns = blocks.shape
    flat = blocks.reshape(n_dofs, n_faces * n_columns)
    h_flat = projected_green_action(mass, coarse_injection, flat)
    h_blocks = h_flat.reshape(n_dofs, n_faces, n_columns)

    k = np.empty((n_faces, n_faces), dtype=float)
    k_fine = np.empty_like(k)
    k_coarse = np.empty_like(k)
    mass_inv_blocks = np.linalg.solve(np.asarray(mass, dtype=float), flat)
    mass_inv_blocks = mass_inv_blocks.reshape(n_dofs, n_faces, n_columns)
    a = np.asarray(coarse_injection, dtype=float)
    coarse_gram = a.T @ np.asarray(mass, dtype=float) @ a
    coarse_rhs = np.einsum("nr,nfc->rfc", a, blocks)
    coarse_solutions = np.linalg.solve(
        coarse_gram, coarse_rhs.reshape(coarse_gram.shape[0], -1)
    ).reshape(coarse_gram.shape[0], n_faces, n_columns)

    for i in range(n_faces):
        for j in range(n_faces):
            k[i, j] = np.sum(blocks[:, i, :] * h_blocks[:, j, :])
            k_fine[i, j] = np.sum(blocks[:, i, :] * mass_inv_blocks[:, j, :])
            k_coarse[i, j] = np.sum(coarse_rhs[:, i, :] * coarse_solutions[:, j, :])
    return {
        "gram": k,
        "fine_green": k_fine,
        "coarse_subtraction": k_coarse,
        "reconstruction_error": float(np.linalg.norm(k - (k_fine - k_coarse))),
    }
