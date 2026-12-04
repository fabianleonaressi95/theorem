"""Phasor-domain AC impedance and mutual-inductance audit on Q6 loops.

Loop currents are represented in a selected face-boundary basis C = D1[F,:].T.
The imposed face fluxes are external data; this module does not infer a 3D
winding, magnetic permeability, or flux map from Kathara/Q6 geometry.
"""
from __future__ import annotations

import numpy as np
from audits.aquarius_q6_em_bridge import D0, D1


def solve_q6_phasor_loops(
    face_indices,
    resistance_edges,
    inductance_edges,
    omega,
    flux_faces,
):
    """Solve (C.T (R + i*omega*L) C) I = -i*omega*Phi.

    Phasors use peak amplitudes, so average real power carries the factor 1/2.
    R is a positive diagonal edge-resistance operator. L is a real symmetric
    positive-semidefinite edge-inductance matrix, including mutual terms.
    """
    face_indices = np.asarray(face_indices, dtype=int)
    r = np.asarray(resistance_edges, dtype=float)
    L = np.asarray(inductance_edges, dtype=float)
    flux = np.asarray(flux_faces, dtype=complex)
    omega = float(omega)

    if face_indices.ndim != 1 or face_indices.size == 0:
        raise ValueError("face_indices must be a non-empty one-dimensional array")
    if len(set(face_indices.tolist())) != face_indices.size:
        raise ValueError("face_indices must be unique")
    if np.any(face_indices < 0) or np.any(face_indices >= D1.shape[0]):
        raise ValueError("face index outside Q6")
    if r.shape != (D0.shape[0],) or np.any(~np.isfinite(r)) or np.any(r <= 0):
        raise ValueError("edge resistances must be finite and strictly positive")
    if L.shape != (D0.shape[0], D0.shape[0]) or not np.all(np.isfinite(L)):
        raise ValueError("inductance_edges must be a finite 192 x 192 matrix")
    if not np.allclose(L, L.T, atol=1e-12, rtol=0.0):
        raise ValueError("inductance matrix must be reciprocal (symmetric)")
    if np.linalg.eigvalsh(L).min() < -1e-10:
        raise ValueError("inductance matrix must be positive semidefinite")
    if not np.isfinite(omega) or omega < 0:
        raise ValueError("angular frequency must be finite and non-negative")
    if flux.shape != (face_indices.size,) or not np.all(np.isfinite(flux)):
        raise ValueError("flux_faces must contain one finite phasor per selected face")

    # C maps oriented loop currents to oriented edge currents.
    C = D1[face_indices, :].T.astype(float)
    if np.linalg.matrix_rank(C) != face_indices.size:
        raise ValueError("selected face boundaries are linearly dependent")

    R = np.diag(r)
    Z_edges = R + 1j * omega * L
    Z_loops = C.T @ Z_edges @ C
    emf_loops = -1j * omega * flux
    loop_currents = np.linalg.solve(Z_loops, emf_loops)
    edge_currents = C @ loop_currents
    edge_voltage_drops = Z_edges @ edge_currents

    kcl_residual = D0.T @ edge_currents
    kvl_residual = C.T @ edge_voltage_drops - emf_loops
    p_source = 0.5 * float(np.real(np.vdot(loop_currents, emf_loops)))
    p_joule = 0.5 * float(np.real(np.vdot(edge_currents, R @ edge_currents)))
    L_loops = C.T @ L @ C

    return {
        "loop_currents": loop_currents,
        "edge_currents": edge_currents,
        "loop_impedance": Z_loops,
        "loop_inductance": L_loops,
        "induced_emf": emf_loops,
        "kcl_max_residual": float(np.max(np.abs(kcl_residual))),
        "kvl_max_residual": float(np.max(np.abs(kvl_residual))),
        "reciprocity_max_residual": float(np.max(np.abs(Z_loops - Z_loops.T))),
        "inductance_min_eigenvalue": float(np.linalg.eigvalsh(L).min()),
        "mutual_inductance": complex(L_loops[0, 1]) if face_indices.size > 1 else 0j,
        "mutual_impedance": complex(Z_loops[0, 1]) if face_indices.size > 1 else 0j,
        "source_average_power": p_source,
        "joule_average_power": p_joule,
        "power_balance_abs_error": abs(p_source - p_joule),
    }


def audit_q6_ac_mutual_inductance():
    """Deterministic two-loop Q6 test with a PSD reciprocal edge L matrix."""
    n_edges = D0.shape[0]
    resistance = 1.0 + 1e-3 * np.arange(n_edges)
    inductance = np.diag(np.full(n_edges, 0.02))
    C = D1[[0, 1], :].T.astype(float)
    coupling_profile = C[:, 0] + 0.5 * C[:, 1]
    inductance += 0.005 * np.outer(coupling_profile, coupling_profile)
    return solve_q6_phasor_loops(
        face_indices=[0, 1],
        resistance_edges=resistance,
        inductance_edges=inductance,
        omega=50.0,
        flux_faces=np.array([1.0e-3, 0.7e-3], dtype=complex),
    )


if __name__ == "__main__":
    result = audit_q6_ac_mutual_inductance()
    for key, value in result.items():
        print(f"{key}: {value}")
