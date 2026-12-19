"""Discrete Cartan structure on Q6: coframe, torsion, curvature, Bianchi.

Phase 6 of the Q6 -> continuum -> Cartan bridge. Builds on the audited
SE(3) affine link construction (scripts/audit_q6_discrete_cartan.py and
scripts/audit_q6_se3_cartan_bianchi.py): each directed edge carries a
Cartan-group element (U_e, b_e) in SE(3) = SO(3) semidirect R^3 with
b_e = U_e theta_e, where U_e is the rotational link and theta_e the
coframe increment.

The six-face cube product of affine holonomies equals (I, 0) to numerical
precision on all 160 cubes. This is an integrated, path-ordered SE(3)
groupoid identity. Its rotational and translational components are
consistent with the two Cartan Bianchi identities, but this finite lattice
identity is not by itself a derivation of either differential identity.
Separating and recovering D_omega Omega = 0 and
D_omega T = Omega wedge e in the h -> 0 limit remains OPEN.

The gauge-curvature of PR #1449 is the rotational part U_e of this
Cartan connection; it is NOT identified with Cartan curvature Omega
until the coframe sector is included -- which it is here, but the
continuum-limit identification remains OPEN.
"""
from __future__ import annotations

import numpy as np

from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes)
from scripts.audit_q6_se3_cartan_bianchi import (
    IDENTITY, build_se3_links, cube_bianchi, face_holonomies, se3_distance)


def cartan_connection():
    """SE(3) Cartan links on all 384 directed Q6 edges."""
    return build_se3_links()


def cartan_bianchi_residuals(data=None):
    """Per-cube SE(3) Bianchi residuals (rotation, translation parts)."""
    if data is None:
        data = cartan_connection()
    rot_res, trans_res = [], []
    for base, axes in data["cubes"]:
        H = cube_bianchi(data["links"], base, axes)
        dr, dt = se3_distance(H, IDENTITY)
        rot_res.append(dr)
        trans_res.append(dt)
    return {
        "n_cubes": len(rot_res),
        "rotation_max": float(max(rot_res)),
        "translation_max": float(max(trans_res)),
        "rotation_mean": float(np.mean(rot_res)),
        "translation_mean": float(np.mean(trans_res)),
    }


def cartan_bianchi_identities_report(data=None):
    """Epistemic summary of the two Cartan Bianchi identities on Q6."""
    if data is None:
        data = cartan_connection()
    res = cartan_bianchi_residuals(data)
    curved = data["curved_reference"]
    holonomies = face_holonomies(data["links"])
    torsion_norms = np.array([
        np.linalg.norm(H[0].T @ H[1]) for H in holonomies])
    rot_angles = []
    for H in holonomies:
        c = (np.trace(H[0]) - 1.0) / 2.0
        rot_angles.append(float(np.arccos(np.clip(c, -1.0, 1.0))))
    return {
        "status": "NUMERIC_LATTICE_CARTAN_STRUCTURE",
        "cartan_connection": "SE(3) = SO(3) semidirect R^3 per directed "
                             "edge; (U_e, b_e) with b_e = U_e theta_e",
        "coframe": "spatial_coframes from the archived RGS seed",
        "face_torsion": "tau_p = H_p^T t_p (developed closure defect)",
        "face_curvature": "ordered SO(3) link holonomy H_p",
        "bianchi": res,
        "lattice_identities": {
            "D_omega_Omega_eq_0": "EXACT on the lattice: rotational part "
                                  "of the SE(3) cube product is I",
            "D_omega_T_eq_Omega_wedge_e": "EXACT only in integrated "
                "SE(3) form jointly with the curvature identity; "
                "separated infinitesimal form is OPEN",
        },
        "torsion_norm_mean": float(np.mean(torsion_norms)),
        "torsion_norm_max": float(np.max(torsion_norms)),
        "face_holonomy_angle_mean": float(np.mean(rot_angles)),
        "open_items": [
            "OPEN: continuum limit h->0 of the Cartan structure (Phase 3-5 "
            "machinery not yet applied to SE(3))",
            "OPEN: separated verification of D_omega T = Omega wedge e",
            "OPEN: identification with spacetime Cartan geometry / TEGR",
            "OPEN: any binocular-vision or physiological interpretation",
        ],
    }
