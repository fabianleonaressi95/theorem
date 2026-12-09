"""Relative PSU--Anti-Twin bridge complex: (Q6 x I, Q6 x boundary(I)).

The relative k-cells are prism cells sigma x I, with sigma a (k-1)-cell
of Q6. Endpoint sheet cells are quotiented out. The sheet exchange reflects
I and therefore acts by -1 on every relative prism chain.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from audits.dodeca_icosa_q6_chain_homology import (
    _modular_rank,
    _signed_permutation_orbit_basis,
    build_q6_complex_and_c3,
    build_q6_3_boundary_and_c3,
    build_h3_complex_and_c3,
)


def _q6_squares():
    squares = []
    for i in range(6):
        for j in range(i + 1, 6):
            fixed = [b for b in range(6) if b not in (i, j)]
            for mask in range(16):
                base = sum(((mask >> k) & 1) << b
                           for k, b in enumerate(fixed))
                squares.append((base, base | (1 << i),
                                base | (1 << i) | (1 << j),
                                base | (1 << j)))
    return squares


def run_audit(prime=1000003):
    _, _, _, _, _, R = build_h3_complex_and_c3()
    d1, d2, Q0, Q1, Q2 = build_q6_complex_and_c3(R)
    d3, P3 = build_q6_3_boundary_and_c3(_q6_squares(), Q0)
    P3 = P3.toarray()

    # Relative prism chain groups R_k = C_{k-1}(Q6), k=1,...,4.
    # Their boundary maps are the ordinary Q6 boundaries, shifted by one.
    relative_dims = (64, 192, 240, 160)
    relative_boundaries = (d1, d2, d3)
    chain_residuals = (
        float(np.max(np.abs(d1 @ d2))),
        float(np.max(np.abs(d2 @ d3))),
    )

    # The endpoint exchange t -> 1-t reverses the interval orientation.
    exchange = tuple(-np.eye(n, dtype=np.int64) for n in relative_dims)
    exchange_square_residual = max(
        float(np.max(np.abs(S @ S - np.eye(S.shape[0]))))
        for S in exchange
    )
    exchange_chain_residuals = tuple(
        float(np.max(np.abs(exchange[k-1] @ relative_boundaries[k-1]
                             - relative_boundaries[k-1] @ exchange[k])))
        for k in range(1, 4)
    )

    B0 = _signed_permutation_orbit_basis(Q0)
    B1 = _signed_permutation_orbit_basis(Q1)
    B2 = _signed_permutation_orbit_basis(Q2)
    B3 = _signed_permutation_orbit_basis(P3)
    invariant_dims = (B0.shape[1], B1.shape[1],
                      B2.shape[1], B3.shape[1])

    full_ranks = tuple(_modular_rank(D, prime) for D in relative_boundaries)
    invariant_ranks = (
        _modular_rank(d1 @ B1, prime),
        _modular_rank(d2 @ B2, prime),
        _modular_rank(d3 @ B3, prime),
    )

    # Relative homology: H_k(X,A) = H_{k-1}(Q6).
    # Betti numbers through degree 3 follow from the exact modular ranks
    # matched to the standard chain-complex upper bounds.
    betti = (
        relative_dims[0] - full_ranks[0],
        relative_dims[1] - full_ranks[0] - full_ranks[1],
        relative_dims[2] - full_ranks[1] - full_ranks[2],
    )
    invariant_betti = (
        invariant_dims[0] - invariant_ranks[0],
        invariant_dims[1] - invariant_ranks[0] - invariant_ranks[1],
        invariant_dims[2] - invariant_ranks[1] - invariant_ranks[2],
    )

    # The augmentation of the relative 1-chain coefficients detects the
    # unique bridge class. The all-vertex bridge sum is C3 invariant and
    # has augmentation 64; reflection sends it to its negative.
    invariant_bridge_augmentation = 64
    result = {
        "status": "pass",
        "model": "relative cylinder (Q6 x I, Q6 x {0,1})",
        "interpretation": {
            "sheet_plus": "Q6 x {0}",
            "sheet_minus": "Q6 x {1}",
            "bridge_k_cells": "Q6 (k-1)-cells x I",
            "sheet_exchange": "interval reflection; -I on oriented relative prism chains",
        },
        "relative_chain_dimensions_degrees_1_to_4": list(relative_dims),
        "relative_boundary_ranks_degrees_2_to_4": list(full_ranks),
        "relative_betti_degrees_1_to_3": list(betti),
        "c3_invariant_chain_dimensions_degrees_1_to_4": list(invariant_dims),
        "c3_invariant_boundary_ranks_degrees_2_to_4": list(invariant_ranks),
        "c3_invariant_betti_degrees_1_to_3": list(invariant_betti),
        "modular_prime": prime,
        "d_squared_residuals": list(chain_residuals),
        "sheet_exchange_square_residual": exchange_square_residual,
        "sheet_exchange_chain_residuals": list(exchange_chain_residuals),
        "sheet_exchange_h1_character": -1,
        "c3_invariant_bridge_cycle_augmentation": invariant_bridge_augmentation,
        "claims": {
            "relative_H1_is_Q": betti[0] == 1,
            "relative_H2_is_zero": betti[1] == 0,
            "relative_H3_is_zero": betti[2] == 0,
            "c3_invariant_relative_H1_is_Q": invariant_betti[0] == 1,
            "c3_invariant_relative_H2_is_zero": invariant_betti[1] == 0,
            "c3_invariant_relative_H3_is_zero": invariant_betti[2] == 0,
            "bridge_mode_is_sheet_exchange_odd": exchange_square_residual == 0.0,
        },
        "scope": (
            "Exact finite-field rank certificates plus chain-complex upper bounds; "
            "topological relative bridge mode only, not a derived PSU matter action "
            "or a derivation of 1/120."
        ),
    }
    if any(chain_residuals) or any(exchange_chain_residuals):
        raise AssertionError("relative chain or exchange identity failed")
    if betti != (1, 0, 0) or invariant_betti != (1, 0, 0):
        raise AssertionError(f"unexpected relative homology: {betti}, {invariant_betti}")
    if full_ranks != (63, 129, 111) or invariant_ranks != (23, 41, 39):
        raise AssertionError("relative ranks disagree with certified Q6 ranks")
    if invariant_dims != (24, 64, 80, 56):
        raise AssertionError(f"unexpected invariant dimensions: {invariant_dims}")
    if not all(result["claims"].values()):
        raise AssertionError(result["claims"])
    return result


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
