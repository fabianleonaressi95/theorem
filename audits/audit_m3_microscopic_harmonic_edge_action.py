"""Microscopic edge-level variational origin of the M3 three-mode action.

The edge action is defined on the exact harmonic cochain subspace.  Its
projection is checked symbolically over QQ, including the Anti-Twin penalty.
This is a finite-complex variational derivation, not a continuum or empirical
PSU identification.
"""
from __future__ import annotations

import json
import sympy as sp

from audits.audit_m3_d4_harmonic_h1_representation import _orbit_boundaries
from audits.audit_m3_harmonic_psu_antitwin_effective_action import (
    _generated_group, _edge_action, _matrix_json,
)
from audits.audit_m3_d4_orbit_edge_hodge import _compose


def run_audit():
    K, R, S, d4, edges, B1, B2 = _orbit_boundaries()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    constraints = B1.col_join(B2.T)
    H = sp.Matrix.hstack(*constraints.nullspace())
    if H.shape != (256, 3):
        raise ArithmeticError(f"unexpected harmonic basis shape {H.shape}")
    M = H.T * H

    identity = tuple(range(64))
    T = tuple(K.vertex_index[tuple(1 - bit for bit in vertex)]
              for vertex in K.vertices)
    J = _edge_action(T, edges, edge_index)
    if J.T * J != sp.eye(256) or J**2 != sp.eye(256):
        raise ArithmeticError("edge Anti-Twin action is not an orthogonal involution")

    rho = M.inv() * H.T * J * H
    if H * rho != J * H or rho**2 != sp.eye(3):
        raise ArithmeticError("Anti-Twin does not induce an involution on H1")
    Pi = (sp.eye(256) - J) / 2
    P = (sp.eye(3) - rho) / 2
    if Pi**2 != Pi or Pi.T != Pi:
        raise ArithmeticError("microscopic odd-parity operator is not an orthogonal projector")
    if H.T * Pi * H != M * P:
        raise ArithmeticError("projected microscopic parity penalty differs from M*Pminus")

    group = _generated_group((R, S, T), identity)
    unseen = set(range(256))
    edge_orbits = []
    while unseen:
        seed = min(unseen)
        u, v = edges[seed]
        orbit = {edge_index[(min(g[u], g[v]), max(g[u], g[v]))]
                 for g in group}
        if not orbit <= unseen:
            raise ArithmeticError("group edge orbits are not disjoint")
        edge_orbits.append(sorted(orbit))
        unseen -= orbit
    if len(edge_orbits) != 23:
        raise ArithmeticError(f"expected 23 edge orbits, got {len(edge_orbits)}")

    selected = None
    selected_orbit = None
    Wdiag = None
    Q = None
    for i, orbit in enumerate(edge_orbits):
        diag = sp.diag(*[1 if j in set(orbit) else 0 for j in range(256)])
        candidate = H.T * diag * H
        if candidate != sp.zeros(3):
            selected, selected_orbit, Wdiag, Q = i, orbit, diag, candidate
            break
    if Wdiag is None:
        raise ArithmeticError("no nonzero invariant edge-orbit constitutive weight")
    if J.T * Wdiag * J != Wdiag:
        raise ArithmeticError("selected edge weight is not Anti-Twin invariant")
    for g in d4:
        Jg = _edge_action(g, edges, edge_index)
        if Jg.T * Wdiag * Jg != Wdiag:
            raise ArithmeticError("selected edge weight is not D4 invariant")

    eps, eta, kappa = sp.symbols("epsilon eta kappa", real=True)
    A = sp.eye(256) + eps * Wdiag + eta * Pi
    # This is an oscillator ansatz restricted to H1, not a gauge-invariant
    # quadratic action on the full edge-cochain space.  The Ward condition
    # from the Maxwell protocol is A * B1.T == 0; it fails already at
    # epsilon=eta=0, where the residual is B1.T of rank 63.
    ward_residual = A * B1.T
    if ward_residual == sp.zeros(256, 64):
        raise ArithmeticError("unexpected full-edge Ward identity for the restricted oscillator ansatz")
    ward_residual_at_zero = B1.T
    if ward_residual_at_zero.rank() != B1.rank() or B1.rank() != 63:
        raise ArithmeticError("unexpected rank of the full-edge gauge Ward residual")
    Kmic = H.T * A * H
    Keff = M + eps * Q + eta * M * P
    if sp.simplify(Kmic - Keff) != sp.zeros(3):
        raise ArithmeticError("microscopic edge action does not project to the claimed K_eff")

    # Variation of S[a] with a=Hq gives M*qddot + kappa*Keff*q = 0.
    q = sp.Matrix(sp.symbols("q0:3"))
    qdot = sp.Matrix(sp.symbols("v0:3"))
    qddot = sp.Matrix(sp.symbols("acc0:3"))
    L = (qdot.T * M * qdot)[0] / 2 - kappa * (q.T * Keff * q)[0] / 2
    dL_dqdot = sp.Matrix([sp.diff(L, v) for v in qdot])
    dL_dq = sp.Matrix([sp.diff(L, x) for x in q])
    euler_lagrange = sp.simplify(
        sp.Matrix([sum(sp.diff(dL_dqdot[i], qdot[j]) * qddot[j]
                       for j in range(3)) for i in range(3)]) - dL_dq
    )
    expected_el = M * qddot + kappa * Keff * q
    if sp.simplify(euler_lagrange - expected_el) != sp.zeros(3, 1):
        raise ArithmeticError("projected Euler-Lagrange equations do not match")

    return {
        "audit": "M3_MICROSCOPIC_HARMONIC_EDGE_ACTION",
        "arithmetic": "exact rational and symbolic SymPy algebra",
        "edge_complex": {"vertices": 64, "edges": 256, "square_2_cells": 384,
                         "harmonic_dimension": 3},
        "anti_twin_edge_operator": {
            "J_squared_identity": True, "J_orthogonal": True,
            "Pi_minus_symmetric_idempotent": True,
            "Pi_minus_definition": "(I_256 - J_T)/2",
            "projected_identity_Ht_Pi_H": "M*P_minus",
            "rho_T": _matrix_json(rho),
            "P_minus": _matrix_json(P),
        },
        "constitutive_anisotropy": {
            "D4_AntiTwin_edge_orbits": len(edge_orbits),
            "selected_orbit_index": selected,
            "selected_orbit_size": len(selected_orbit),
            "Q": _matrix_json(Q),
            "invariant_under_D4_and_AntiTwin": True,
        },
        "full_edge_gauge_status": {
            "Ward_identity_A_B1T_zero": False,
            "ward_residual_rank_at_epsilon_eta_zero": ward_residual_at_zero.rank(),
            "scope": "The quadratic oscillator is defined only after restricting a=Hq to the harmonic subspace; it is not a gauge-invariant action on all edge cochains.",
            "required_for_full_gauge_theory": "Replace the full-edge potential by a gauge-covariant construction satisfying Pi*B1.T=0, as required by the finite Maxwell Ward protocol."
        },
        "microscopic_action": {
            "field": "a(t) = H*q(t) in ker(B1) intersect ker(B2.T)",
            "Lagrangian": "1/2*a_dot.T*a_dot - kappa/2*a.T*(I + epsilon*W_O + eta*Pi_minus)*a",
            "edge_stiffness": "I_256 + epsilon*W_O + eta*Pi_minus",
            "projected_stiffness": "M + epsilon*Q + eta*M*P_minus",
            "projection_identity_exact": True,
            "Euler_Lagrange": "M*q_ddot + kappa*(M + epsilon*Q + eta*M*P_minus)*q = 0",
            "variation_verified_exactly": True,
        },
        "epistemic_status": (
            "Exact variational derivation on the finite harmonic edge space. "
            "The edge constitutive weights and parity penalty are explicit model "
            "choices; no continuum PSU sheet interpretation or empirical coupling is implied."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
