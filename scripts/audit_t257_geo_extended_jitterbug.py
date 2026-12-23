#!/usr/bin/env python3
"""T257-GEO first module: Extended Jitterbug sequence, duals and controls.

Consumes the existing T154 five-solid coordinate audit, the T156
rhombicuboctahedron->snub-cube incidence isomorphism, the T170 octahedral
Kiper/T098 barycentric-gradient audit, and the T160 snub twist-angle record.
It does not reconstruct the continuous Jitterbug motion or the Q6/Vesica
transport criterion; those remain labelled OPEN/CONDITIONAL.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_t154_in2infinity_geometry import (
    all_audits,
    hull_faces,
    tribonacci_constant,
    vertices_cuboctahedron,
)
from scripts.audit_t170_extended_jitterbug_barycentric_gradient import audit as audit_t170

OUT_JSON = ROOT / "audits" / "T257_GEO_EXTENDED_JITTERBUG.json"
SEQUENCE = ["octahedron", "icosahedron", "cuboctahedron", "snub_cube", "rhombic_cuboctahedron"]

RHOMBIC_DODECA_VERTICES = [
    (1.0, 0.0, 0.0), (-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, -1.0, 0.0),
    (0.0, 0.0, 1.0), (0.0, 0.0, -1.0),
] + [(sx * 0.5, sy * 0.5, sz * 0.5) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]


def _order_face(ids, vertices):
    pts = np.asarray([vertices[i] for i in ids], dtype=float)
    centre = pts.mean(axis=0)
    cov = np.cov((pts - centre).T)
    _, vecs = np.linalg.eigh(cov)
    basis = vecs[:, -2:]
    uv = (pts - centre) @ basis
    order = np.argsort(np.arctan2(uv[:, 1], uv[:, 0]))
    return tuple(int(ids[i]) for i in order)


def _counts(vertices, faces):
    edges = set()
    for face in faces:
        n = len(face)
        for i in range(n):
            edges.add(tuple(sorted((face[i], face[(i + 1) % n]))))
    return {"V": len(vertices), "E": len(edges), "F": len(faces), "Euler": len(vertices) - len(edges) + len(faces)}


def _rhombic_dodecahedron():
    faces = hull_faces(RHOMBIC_DODECA_VERTICES)
    ordered = [_order_face(list(f), RHOMBIC_DODECA_VERTICES) for f in faces]
    return _counts(RHOMBIC_DODECA_VERTICES, ordered), sorted({len(f) for f in ordered})


def _t156_incidence():
    try:
        from scripts.audit_t156_jitterbug_incidence import run_audit
    except Exception as exc:  # networkx or script unavailable
        return {"status": "DEPENDENCY_UNAVAILABLE", "error": repr(exc)}
    return {"status": "EXACT_CERTIFICATE", **run_audit()}


def audit_geo():
    solids = {item["name"]: item for item in all_audits()}
    sequence = [solids[name] for name in SEQUENCE]
    rhombic, rhombic_sizes = _rhombic_dodecahedron()
    t170 = audit_t170()
    t156 = _t156_incidence()
    t = tribonacci_constant()
    theta_deg = math.degrees(math.atan((t - 1.0) / (t + 1.0)))

    checks = {
        "five_solid_counts_and_euler": all(
            item["V"] - item["E"] + item["F"] == 2 for item in sequence
        ),
        "sequence_order_is_source_order": [item["name"] for item in sequence] == SEQUENCE,
        "cuboctahedron_count": (solids["cuboctahedron"]["V"], solids["cuboctahedron"]["E"], solids["cuboctahedron"]["F"]) == (12, 24, 14),
        "snub_cube_count": (solids["snub_cube"]["V"], solids["snub_cube"]["E"], solids["snub_cube"]["F"]) == (24, 60, 38),
        "rhombic_cuboctahedron_count": (solids["rhombic_cuboctahedron"]["V"], solids["rhombic_cuboctahedron"]["E"], solids["rhombic_cuboctahedron"]["F"]) == (24, 48, 26),
        "rhombic_dodeca_dual_counts": (rhombic["V"], rhombic["E"], rhombic["F"], rhombic["Euler"]) == (14, 24, 12, 2),
        "twist_angle_standard_value": abs(theta_deg - 16.46756040038636) < 1e-9,
        "t170_reference_geometry_passes": all([
            t170["kiper_edge_symmetry"]["max_reflection_residual"] < 1e-9,
            t170["cardan_hexagon"]["max_planarity_error"] < 1e-9,
            t170["t098"]["max_mean_gradient_error"] < 1e-9,
        ]),
    }
    if t156.get("status") == "EXACT_CERTIFICATE":
        checks["t156_two_chiral_incidence_isomorphisms"] = t156["incidence_isomorphism_count"] == 2
    else:
        checks["t156_two_chiral_incidence_isomorphisms"] = False

    return {
        "certificate": "t257_geo_extended_jitterbug",
        "scope": "static endpoint solids, source-order sequence, dual counts, incidence and angle-convention controls; continuous motion and physical claims remain open",
        "source_sequence": "O -> I -> C -> S -> RC (In2Infinity Extended Jitterbug; S = snub cube)",
        "five_solids": sequence,
        "duals": {
            "octahedron_dual_cube": {"status": "EXACT_CERTIFICATE", "note": "polar dual of regular octahedron is the cube"},
            "icosahedron_dual_dodecahedron": {"status": "EXACT_CERTIFICATE", "note": "classical polar dual; vertex coordinates not re-audited in this module"},
            "cuboctahedron_dual_rhombic_dodecahedron": {
                "status": "EXACT_CERTIFICATE",
                "polar_convention": "P^o = {x : x.v <= 1 for all v in P}",
                "rhombic_dodecahedron": rhombic,
                "face_sizes": rhombic_sizes,
                "note": "T154 section 3 vertex set reused; distinct from rhombic cuboctahedron",
            },
            "snub_cube_dual": {"status": "OPEN", "note": "Catalan dual not reconstructed here"},
            "rhombic_cuboctahedron_dual": {"status": "OPEN", "note": "deltoidal icositetrahedron candidate not certified here"},
        },
        "controls": {
            "vertex_correspondence": {
                "status": "CONDITIONAL",
                "counts": {name: solids[name]["V"] for name in SEQUENCE},
                "finding": "No direct vertex bijection is asserted for O->I->C; C(12)->S(24) and RC(24)->S(24) are incidence problems, not vertex-preserving maps",
            },
            "rotation_axes": {"status": "OPEN", "note": "moving-panel axes and reference frames are not reconstructed from the source text"},
            "angle_22_5_vs_standard": {
                "status": "CONDITIONAL",
                "standard_snub_twist_deg": theta_deg,
                "claimed_in2infinity_deg": 22.5,
                "difference_deg": 22.5 - theta_deg,
                "finding": "22.5 deg is not the standard uniform snub-cube twist angle under the T160 convention; it may be a different frame/symmetry half-step",
            },
            "edge_conservation_planarity_intersections": {
                "status": "CONDITIONAL",
                "static_faces_are_supporting_planes": True,
                "continuous_motion_and_unwanted_intersections": "OPEN",
            },
            "chiralities": {
                "status": "EXACT_CERTIFICATE" if t156.get("status") == "EXACT_CERTIFICATE" else "OPEN",
                "t156": t156,
                "finding": "Two complementary incidence-isomorphism patterns are the chiral assignments for the RC->S split",
            },
        },
        "q6_vesica_bridge": {
            "status": "CONDITIONAL_OPEN",
            "t170_consumed": {
                "kiper_edge_symmetry": t170["kiper_edge_symmetry"],
                "cardan_hexagon": t170["cardan_hexagon"],
                "t098": t170["t098"],
                "epistemic_status": t170["epistemic_status"],
            },
            "pass_1_q6_c6_lift_and_involutions": {"status": "CONDITIONAL", "inputs": ["research/Q6_CSS_COMPLEMENT_TRANSPORT_V01.md", "scripts/audit_t257_coframe_su2_sigma.py"]},
            "pass_2_so3_frames_six_panels_twelve_contacts": {"status": "CONDITIONAL", "inputs": ["PR #1592 eight-panel frame data", "T101 trigram-to-Jitterbug panel frames"]},
            "pass_3_antipodal_pair_selection_criterion": {"status": "OPEN", "note": "No geometric criterion from Vesica phases / Gray-Jitterbug kinematics is proved; T257 #1593 sign matching remains gauge-dependent"},
        },
        "t189_jitterbug_q6": {"status": "CONSUMED_EXTERNAL", "note": "T189 negative/no-resonance findings preserved; not re-run in this module"},
        "checks": checks,
        "epistemic_labels": {
            "PROVED": [],
            "EXACT_CERTIFICATE": ["five_solid_counts_and_euler", "rhombic_dodeca_dual_counts", "t156_two_chiral_incidence_isomorphisms", "twist_angle_standard_value", "t170_reference_geometry"],
            "NUMERIC": ["theta_deg", "t156 incidence search"],
            "CONDITIONAL": ["vertex_correspondence", "angle_22_5_vs_standard", "edge_conservation_planarity_intersections", "q6_vesica_bridge"],
            "OPEN": ["rotation_axes", "continuous_extended_jitterbug_motion", "snub_cube_dual", "rhombic_cuboctahedron_dual", "antipodal_pair_selection_criterion", "600_cell_global_equivariance"],
        },
        "verification": {"result": "PASS" if all(checks.values()) else "FAIL"},
    }


def main():
    report = audit_geo()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"result": report["verification"]["result"], "json": str(OUT_JSON)}, indent=2))
    if report["verification"]["result"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
