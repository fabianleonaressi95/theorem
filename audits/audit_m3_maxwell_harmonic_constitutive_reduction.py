"""Exact Maxwell cochain reduction on the M3 orbit complex.

The model is temporal-gauge Maxwell theory on the finite spatial 2-complex:
electric energy uses an edge Hodge constitutive matrix C1, magnetic energy
uses the coboundary D1=B2.T and a positive face constitutive matrix C2.
The audit deliberately tests whether the three harmonic modes acquire
Maxwell restoring forces. They do not: D1 H=0 exactly.

This is not yet a full Maxwell-Cartan discretization. A Cartan torsion term
requires a specified discrete wedge/cup product and an independent
Lie-algebra-valued connection; neither is silently invented here.
"""
from __future__ import annotations

import json
import sympy as sp

from audits.audit_m3_d4_harmonic_h1_representation import _orbit_boundaries
from audits.audit_m3_harmonic_psu_antitwin_effective_action import (
    _generated_group, _matrix_json,
)
from audits.audit_m3_microscopic_harmonic_edge_action import _edge_action


def run_audit():
    K, R, S, d4, edges, B1, B2 = _orbit_boundaries()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    D1 = B2.T
    H = sp.Matrix.hstack(*(B1.col_join(D1).nullspace()))
    if H.shape != (256, 3):
        raise ArithmeticError(f"expected 256x3 harmonic basis, got {H.shape}")
    if B1 * H != sp.zeros(64, 3) or D1 * H != sp.zeros(384, 3):
        raise ArithmeticError("H is not exactly closed and coclosed")

    M0 = H.T * H
    identity = tuple(range(64))
    T = tuple(K.vertex_index[tuple(1-bit for bit in vertex)]
              for vertex in K.vertices)
    group = _generated_group((R, S, T), identity)

    unseen = set(range(len(edges)))
    selected_orbit = None
    selected_index = None
    while unseen:
        seed = min(unseen)
        u, v = edges[seed]
        orbit = {edge_index[(min(g[u], g[v]), max(g[u], g[v]))]
                 for g in group}
        if not orbit <= unseen:
            raise ArithmeticError("D4 x Anti-Twin edge orbits overlap")
        unseen -= orbit
        if selected_orbit is None:
            weights = [1 if j in orbit else 0 for j in range(len(edges))]
            candidate = H.T * sp.diag(*weights) * H
            if candidate != sp.zeros(3):
                selected_orbit = sorted(orbit)
                selected_index = 0  # canonical orbit enumeration starts at zero
                break
    if selected_orbit is None:
        raise ArithmeticError("no nontrivial invariant edge orbit")
    # Recover its canonical orbit index without relying on a set iteration.
    unseen = set(range(len(edges)))
    orbit_index = 0
    while unseen:
        seed = min(unseen)
        u, v = edges[seed]
        orbit = {edge_index[(min(g[u], g[v]), max(g[u], g[v]))]
                 for g in group}
        if sorted(orbit) == selected_orbit:
            selected_index = orbit_index
            break
        unseen -= orbit
        orbit_index += 1

    w = sp.diag(*[1 if j in set(selected_orbit) else 0
                  for j in range(len(edges))])
    alpha = sp.symbols("alpha", real=True)
    C1 = sp.eye(len(edges)) + alpha*w
    C2 = sp.eye(B2.cols)  # positive unit face Hodge constitutive matrix
    M_alpha = H.T*C1*H
    magnetic_operator = D1.T*C2*D1
    V_harmonic = H.T*magnetic_operator*H
    if V_harmonic != sp.zeros(3):
        raise ArithmeticError("Maxwell magnetic energy should vanish on H1")
    if sp.simplify(M_alpha - (M0 + alpha*H.T*w*H)) != sp.zeros(3):
        raise ArithmeticError("edge Hodge projection identity failed")

    # Exact positivity for alpha >= 0 follows from C1=I+alpha W, W>=0.
    if M0.det() <= 0:
        raise ArithmeticError("unweighted harmonic kinetic metric is not positive definite")
    if (H.T*w*H).is_positive_semidefinite is False:
        raise ArithmeticError("orbit-induced edge constitutive correction is not PSD")

    q = sp.Matrix(sp.symbols("q0:3"))
    qdot = sp.Matrix(sp.symbols("v0:3"))
    qddot = sp.Matrix(sp.symbols("acc0:3"))
    L = (qdot.T*M_alpha*qdot)[0]/2 - (q.T*V_harmonic*q)[0]/2
    dL_dqdot = sp.Matrix([sp.diff(L, v) for v in qdot])
    dL_dq = sp.Matrix([sp.diff(L, x) for x in q])
    EL = sp.Matrix([
        sum(sp.diff(dL_dqdot[i], qdot[j])*qddot[j] for j in range(3))
        for i in range(3)
    ]) - dL_dq
    if sp.simplify(EL - M_alpha*qddot) != sp.zeros(3, 1):
        raise ArithmeticError("Maxwell harmonic Euler-Lagrange equation is incorrect")

    return {
        "audit": "M3_MAXWELL_HARMONIC_CONSTITUTIVE_REDUCTION",
        "arithmetic": "exact rational and symbolic SymPy algebra",
        "complex": {"vertices": 64, "edges": 256, "faces_2": 384,
                    "harmonic_dimension": 3},
        "cochain_operators": {
            "D1_definition": "B2.T",
            "D1_H_exact_zero": True,
            "B1_H_exact_zero": True,
        },
        "constitutive_law": {
            "C1_edge": "I_256 + alpha*W_O",
            "C2_face": "I_384",
            "W_O": "indicator of first nonzero D4 x Anti-Twin edge orbit",
            "selected_orbit_index": selected_index,
            "selected_orbit_size": len(selected_orbit),
            "C1_positive_for": "alpha >= 0",
            "M_alpha_at_alpha_zero": _matrix_json(M_alpha.subs(alpha, 0)),
            "Q_O": _matrix_json(H.T*w*H),
            "M_alpha_symbolic": "M0 + alpha*Q_O",
            "M0": _matrix_json(M0),
        },
        "maxwell_action": {
            "L_edge": "1/2*adot.T*C1*adot - 1/2*(D1*a).T*C2*(D1*a)",
            "magnetic_harmonic_matrix": _matrix_json(V_harmonic),
            "magnetic_energy_on_H1": "identically zero",
            "reduced_L": "1/2*qdot.T*M_alpha*qdot",
            "Euler_Lagrange": "M_alpha*q_ddot = 0",
            "restoring_frequencies": ["0", "0", "0"],
            "interpretation": (
                "The three H1 coordinates are flat/global cohomological "
                "Maxwell zero modes on this finite complex, not finite-frequency "
                "propagating photon modes."
            ),
        },
        "cartan_extension": {
            "status": "OPEN",
            "required_fields": [
                "internal-vector-valued coframe edge cochains e^I",
                "independent so(3) or so(1,3)-valued connection edge cochains omega^I_J",
                "a fixed oriented discrete cup/wedge product on the orbit complex",
                "face torsion T^I = D1 e^I + (omega wedge e)^I",
                "connection curvature R = D1 omega + omega wedge omega",
            ],
            "reason_not_fabricated": (
                "The current orbit-complex data define incidence coboundaries "
                "but no selected discrete wedge/cup product or internal gauge "
                "representation. A numerical torsion operator cannot be chosen "
                "without adding those mathematical data."
            ),
        },
        "refinement": {
            "status": "NOT_TESTED",
            "reason": (
                "Only one finite Q6-derived orbit complex is currently specified; "
                "there is no compatible refinement family or transfer maps."
            ),
            "required_next_data": [
                "a nested sequence of orbit complexes K_h",
                "cochain prolongation/restriction maps",
                "uniformly controlled Hodge constitutive tensors",
                "spectral convergence test for the reduced operators",
            ],
        },
        "epistemic_status": (
            "Exact finite-complex Maxwell reduction. It proves the vanishing "
            "of the magnetic restoring operator on the harmonic subspace. "
            "It does not establish a Maxwell-Cartan continuum limit."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
