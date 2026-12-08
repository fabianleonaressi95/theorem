"""Exact finite algebra for hexagram charges on the PSU--Anti-Twin Q6 doublet.

This module is deliberately kinematic: it defines the 64-state hexagram
operators, the internal lower/upper trigram swap, and the independent
two-sheet exchange. It does not assign a physical electric charge or
construct a Lorentzian wormhole.
"""
from __future__ import annotations

import numpy as np


N_Q6 = 64
N_EDGES = 192
N_FACES = 240


def hexagram_data():
    """Return labels and diagonal charge operators in the file's yin/yang convention.

    Bit 0 means yin (-1); bit 1 means yang (+1).
    Lower trigram is v & 7, upper trigram is (v >> 3) & 7.
    """
    v = np.arange(N_Q6, dtype=np.int64)
    bits = ((v[:, None] >> np.arange(6)) & 1)
    tau = 2 * bits - 1
    wt_l = bits[:, :3].sum(axis=1)
    wt_u = bits[:, 3:].sum(axis=1)
    s_l = 2 * wt_l - 3
    s_u = 2 * wt_u - 3
    wt = bits.sum(axis=1)
    q = s_l + s_u
    q_delta = s_l - s_u
    q_cross = s_l * s_u
    parity = (-1) ** wt

    lower = v & 7
    upper = (v >> 3) & 7
    ref = (lower == 0) & (upper == 0)
    sector1 = (lower != 0) & (upper == 0)
    sector2 = (lower == 0) & (upper != 0)
    mixed = (lower != 0) & (upper != 0)

    # Permutation matrix P with P|L,U> = |U,L>.
    swapped = upper + 8 * lower
    P = np.zeros((N_Q6, N_Q6), dtype=np.int8)
    P[swapped, v] = 1

    return {
        "bits": bits,
        "lower": lower,
        "upper": upper,
        "S_L": s_l,
        "S_U": s_u,
        "Q_total": q,
        "Q_delta": q_delta,
        "Q_cross": q_cross,
        "Q_parity": parity,
        "Q_hamming": wt - 3,
        "P_K": np.diag(ref.astype(np.int8)),
        "P_1": np.diag(sector1.astype(np.int8)),
        "P_2": np.diag(sector2.astype(np.int8)),
        "P_M": np.diag(mixed.astype(np.int8)),
        "Q_sector": np.diag(sector1.astype(np.int8) - sector2.astype(np.int8)),
        "T_hex": P,
    }


def two_sheet_operators():
    """Return independent sheet exchange and its odd sheet-charge generator.

    Basis order is (PSU, Anti-Twin); J_sheet = I_64 tensor tau_1.
    """
    I64 = np.eye(N_Q6, dtype=np.int8)
    tau1 = np.array([[0, 1], [1, 0]], dtype=np.int8)
    tau3 = np.diag([1, -1]).astype(np.int8)
    return {
        "J_sheet": np.kron(I64, tau1),
        "Q_sheet_unit": np.kron(I64, tau3),
        "I128": np.eye(2 * N_Q6, dtype=np.int8),
    }


def audit_hexagram_two_sheet():
    """Exact algebraic audit; all reported residuals are integer-valued."""
    d = hexagram_data()
    t = d["T_hex"]
    s = two_sheet_operators()
    j = s["J_sheet"]
    q_sheet = s["Q_sheet_unit"]

    def conjugate(U, A):
        return U @ A @ U.T

    I64 = np.eye(N_Q6, dtype=np.int8)
    I128 = s["I128"]
    J_combined = np.kron(t, np.array([[0, 1], [1, 0]], dtype=np.int8))

    # Sheet-swap and trigram-swap are distinct commuting involutions.
    checks = {
        "T_hex_involution": np.array_equal(t @ t, I64),
        "J_sheet_involution": np.array_equal(j @ j, I128),
        "T_hex_preserves_reference": np.array_equal(conjugate(t, d["P_K"]), d["P_K"]),
        "T_hex_exchanges_sectors_1_2": np.array_equal(conjugate(t, d["P_1"]), d["P_2"]),
        "T_hex_preserves_mixed": np.array_equal(conjugate(t, d["P_M"]), d["P_M"]),
        "T_hex_preserves_total_charge": np.array_equal(conjugate(t, np.diag(d["Q_total"])), np.diag(d["Q_total"])),
        "T_hex_reverses_delta_charge": np.array_equal(conjugate(t, np.diag(d["Q_delta"])), -np.diag(d["Q_delta"])),
        "T_hex_preserves_cross_charge": np.array_equal(conjugate(t, np.diag(d["Q_cross"])), np.diag(d["Q_cross"])),
        "T_hex_reverses_sector_operator": np.array_equal(conjugate(t, d["Q_sector"]), -d["Q_sector"]),
        "sheet_exchange_reverses_sheet_charge": np.array_equal(conjugate(j, q_sheet), -q_sheet),
        "sheet_exchange_commutes_with_internal_swap": np.array_equal(j @ J_combined, J_combined @ j),
        "projectors_sum_to_identity": np.array_equal(d["P_K"] + d["P_1"] + d["P_2"] + d["P_M"], I64),
        "projector_ranks_1_7_7_49": tuple(int(np.trace(d[k])) for k in ("P_K", "P_1", "P_2", "P_M")) == (1, 7, 7, 49),
        "total_charge_spectrum": tuple(sorted(set(map(int, d["Q_total"])))) == (-6, -4, -2, 0, 2, 4, 6),
    }
    return {
        "audit": "PSU_ANTITWIN_Q6_HEXAGRAM_CHARGE",
        "dimensions": {"hexagram_states_per_sheet": 64, "two_sheet_states": 128,
                       "q6_edges_per_sheet": N_EDGES, "q6_faces_per_sheet": N_FACES},
        "projector_ranks": [1, 7, 7, 49],
        "checks": checks,
        "all_checks_passed": bool(all(checks.values())),
        "scope": {
            "exact": [
                "64-state hexagram charge operators and their finite spectra",
                "lower/upper trigram exchange is an involution",
                "trigram exchange preserves the 1+7+7+49 partition and reverses Q_delta",
                "independent two-sheet exchange reverses tau_3 sheet charge",
            ],
            "open": [
                "physical identification of Q6 eigenvalues with electric charge",
                "dynamical conservation for a specified Hamiltonian",
                "interface matching and a closed two-sheet FEEC complex at the throat",
                "Lorentzian spacetime, traversability, and 720-degree spinorial action",
            ],
        },
    }


def charge_intertwiner_residual(Q_plus, Q_minus, W):
    """Return Q_plus W - W Q_minus; vanishing is the exact interface selection rule."""
    Q_plus = np.asarray(Q_plus)
    Q_minus = np.asarray(Q_minus)
    W = np.asarray(W)
    if Q_plus.ndim != 2 or Q_plus.shape[0] != Q_plus.shape[1]:
        raise ValueError("Q_plus must be square")
    if Q_minus.ndim != 2 or Q_minus.shape[0] != Q_minus.shape[1]:
        raise ValueError("Q_minus must be square")
    if W.shape != (Q_plus.shape[0], Q_minus.shape[0]):
        raise ValueError("W must map the minus-sheet space into the plus-sheet space")
    return Q_plus @ W - W @ Q_minus
