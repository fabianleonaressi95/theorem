#!/usr/bin/env python3
"""T302: couple Vesica C3/C6 phases, Stachel-Jessen phi, and Jitterbug panel frames."""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_t101_trigram_to_jitterbug_panel_frames import T142_TRIGRAM_LABELS, panel_label_from_trigram

PHASES_C6 = ("1", "-omega^2", "omega", "-1", "omega^2", "-omega")
C3_POSITIVE_INDICES = (0, 2, 4)

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

def phi_exact_certificate():
    return {
        "tan_phi_half_squared": 2,
        "cos_phi_exact": "-1/3",
        "sin_phi_half_squared": "2/3",
        "cos_phi_half_squared": "1/3",
        "silver_ratio": "1+sqrt(2)",
        "silver_ratio_minus_one": "sqrt(2)=tan(phi/2)",
        "phi_degrees_numeric": math.degrees(math.acos(-1.0 / 3.0)),
    }

def vesica_phase_panel_map():
    panels = tuple(panel_label_from_trigram(t) for t in T142_TRIGRAM_LABELS)
    if len(set(panels)) != 6:
        raise ArithmeticError("T142 labels do not select six distinct panels")
    if any(hamming(panels[i], panels[(i + 1) % 6]) != 1 for i in range(6)):
        raise ArithmeticError("Vesica C6 does not map to adjacent Q3 panels")
    if any(panels[(i + 3) % 6] != tuple(-x for x in panels[i]) for i in range(3)):
        raise ArithmeticError("C6 antipode does not map to panel complement")
    positive = tuple(panels[i] for i in C3_POSITIVE_INDICES)
    if any(hamming(a, b) != 2 for i, a in enumerate(positive) for b in positive[i + 1:]):
        raise ArithmeticError("C3 phase vertices must be distance two in Q3")
    return {
        "phase_order_C6": list(PHASES_C6),
        "trigram_labels": list(T142_TRIGRAM_LABELS),
        "panel_sign_cycle": [list(p) for p in panels],
        "three_positive_C3_phase_panels": [list(p) for p in positive],
        "antipodal_panel_pairs": [[list(panels[i]), list(panels[(i + 3) % 6])] for i in range(3)],
        "C6_edges_are_Q3_contacts": True,
        "C3_phase_vertices_are_pairwise_Hamming_distance_2": True,
        "two_omitted_antipodal_panels": [[1, 1, 1], [-1, -1, -1]],
    }

def three_phase_vesica_certificate():
    omega = complex(-0.5, math.sqrt(3.0) / 2.0)
    z = (1 + 0j, omega, omega ** 2)
    distances = [abs(z[i] - z[j]) for i in range(3) for j in range(i + 1, 3)]
    return {
        "phase_angles_degrees": [0.0, 120.0, 240.0],
        "phasor_sum_abs": abs(sum(z)),
        "pairwise_distance_over_R": distances,
        "pairwise_distance_squared_over_R_squared": [d * d for d in distances],
        "vesica_common_chord_over_R": math.sqrt(3.0),
        "exact_identity": "all three pairwise distances equal sqrt(3)*R, the Vesica common chord",
        "spin_lift": {
            "SO3_generator_angle_degrees": 120,
            "Spin3_quaternion": "q=1/2+(sqrt(3)/2)n, n^2=-1",
            "q_cubed": "-1", "q_sixth": "+1",
            "group_extension": "C6 -> C3 with central kernel C2",
        },
    }

def panel_contact_edges(incidence):
    edges = set()
    for panels in incidence["vertex_panels"].values():
        if len(panels) != 2:
            raise ArithmeticError("each Jitterbug joint must meet exactly two panels")
        a, b = tuple(panels)
        edges.add(tuple(sorted((tuple(a), tuple(b)))))
    return sorted(edges)

def audit(ds=0.02):
    field = build_panel_frame_field(ds=ds)
    labels = [tuple(x) for x in field["labels"]]
    rotations = field["rotations"]
    incidence = panel_incidence()
    contacts = panel_contact_edges(incidence)
    if len(contacts) != 12:
        raise ArithmeticError("expected 12 panel-contact joints")
    index = {label: i for i, label in enumerate(labels)}
    overlaps, max_so3_error = [], 0.0
    for k in range(len(rotations)):
        for a, b in contacts:
            Ra, Rb = rotations[k, index[a]], rotations[k, index[b]]
            Uab = Ra.T @ Rb
            overlaps.append(float(Uab[2, 2]))
            max_so3_error = max(
                max_so3_error,
                float(np.linalg.norm(Uab.T @ Uab - np.eye(3), ord="fro")),
                abs(float(np.linalg.det(Uab)) - 1.0),
            )
    max_phi_residual = max(abs(x + 1.0 / 3.0) for x in overlaps)
    min_overlap, max_overlap = min(overlaps), max(overlaps)
    cycle_map = vesica_phase_panel_map()
    cycle_panels = [tuple(p) for p in cycle_map["panel_sign_cycle"]]
    checkpoints = sorted(set((0, len(rotations) // 2, len(rotations) - 1)))
    matrix_checkpoints = []
    for k in checkpoints:
        panel_frames = [{"panel_sign": list(label), "R_panel_to_world": rotations[k, index[label]].tolist()} for label in labels]
        cycle_relative = []
        for i in range(6):
            a, b = cycle_panels[i], cycle_panels[(i + 1) % 6]
            Uab = rotations[k, index[a]].T @ rotations[k, index[b]]
            cycle_relative.append({
                "phase_edge": [PHASES_C6[i], PHASES_C6[(i + 1) % 6]],
                "panel_edge": [list(a), list(b)],
                "U_ab_RaT_Rb": Uab.tolist(),
                "normal_overlap_U33": float(Uab[2, 2]),
            })
        matrix_checkpoints.append({"path_index": int(k), "all_eight_panel_frames": panel_frames, "six_Vesica_cycle_relative_frames": cycle_relative})
    return {
        "audit": "T302_VESICA_TRIPHASE_STACHEL_JESSEN_JITTERBUG_PANEL_UNIFICATION",
        "status": "PASS" if max_phi_residual < 1e-8 and max_so3_error < 1e-8 else "FAIL",
        "epistemic_status": {
            "Stachel_phi_half_angle_identity": "EXACT_ALGEBRAIC",
            "C3_vesica_chord_identity": "EXACT_EUCLIDEAN",
            "C6_to_six_of_eight_panels": "EXACT_COMBINATORIAL",
            "Gray_path_panel_normal_overlap": "NUMERICALLY_VERIFIED_ON_SAMPLED_CONTINUATION",
            "Jessen_vertex_locus_at_t_1_3_and_2_3": "EXACT_COORDINATE_SIMILARITY",
            "continuous_measured_Vesica_phase_to_actuator_time": "OPEN",
            "full_In2Infinity_five_solid_mechanism_identity": "OPEN",
        },
        "Stachel_panel_angle_phi": {
            **phi_exact_certificate(),
            "relative_frame_entry": "U_ab[2,2] = n_a dot n_b = cos(phi) = -1/3",
            "meaning": "directed normal-normal overlap for adjacent moving triangular panels",
            "not_the_completed_Jessen_polyhedron_face_dihedral": True,
        },
        "Vesica_three_phase": three_phase_vesica_certificate(),
        "Vesica_C6_to_Jitterbug_Q3": cycle_map,
        "Jessen_landmarks": {
            "t_one_third": {"shape_ratio": 2, "tau": "pi/6", "tau_degrees": 30, "vertex_set": "similar to (±2,±1,0) and cyclic permutations", "orientation": "direct"},
            "t_two_thirds": {"shape_ratio": 2, "tau": "pi/2", "tau_degrees": 90, "vertex_set": "same Jessen vertex shape, reflected orientation", "orientation": "reflected"},
            "completed_Jessen_solid_dihedrals": [90, 270],
            "completed_Jessen_solid_dihedral_cosine": 0,
            "warning": "Jessen vertex locus is the Stachel t=1/3,2/3 landmark; its completed-solid dihedrals are not Stachel's moving-panel phi.",
        },
        "Gray_Jitterbug_panel_matrix_audit": {
            "panel_count": 8, "joint_count": 12, "panel_contact_edges": len(contacts),
            "path_samples": int(len(rotations)),
            "relative_frame_definition": "U_ab(s)=R_a(s)^T R_b(s)",
            "normal_overlap_target": -1.0 / 3.0,
            "normal_overlap_min": min_overlap, "normal_overlap_max": max_overlap,
            "max_abs_phi_residual": max_phi_residual,
            "max_relative_SO3_residual": max_so3_error,
            "interpretation": "U_ab[2,2] remains -1/3 on every sampled panel-contact edge along the computed Gray pseudo-arclength path; this is a frame-matrix statement, not a physical hinge-axis claim.",
            "path_parameter": "pseudo-arclength, not physical time",
            "matrix_checkpoints": matrix_checkpoints,
        },
        "exact_representative_contact_certificate": {
            "representative_panels": [[1, 1, 1], [1, 1, -1]],
            "constraint_forms": [
                "Q1=2A, A=x^2-xy-xz+y^2-yz+z^2",
                "Q2=2B, B=x^2+xy+xz+y^2-yz+z^2",
            ],
            "raw_ordered_normal_vectors": ["-A*(1,1,1)", "B*(1,1,-1)"],
            "normal_dot": "-A*B",
            "normal_squared_norms": ["3*A^2", "3*B^2"],
            "constraints_Q1=Q2=1_imply": "A=B=1/2",
            "normalized_normal_dot": "-1/3",
            "extension_to_all_12_contacts": "tetrahedral rotational group acts transitively on the 12 cuboctahedron joints; each joint is one panel-contact edge",
            "classification": "EXACT_ALGEBRAIC_REPRESENTATIVE_PLUS_GROUP_TRANSPORT",
        },
        "matrix_checkpoints": matrix_checkpoints,
        "separation_of_other_angles": {
            "phase_step": "120 degrees",
            "Stachel_tau_at_Jessen_landmarks": ["30 degrees", "90 degrees"],
            "In2Infinity_reported_rotation": "22.5 degrees; axis/frame/panel referent OPEN",
            "Gray_VE_to_icosahedron_gamma": "22.23875609 degrees; distinct quantity",
            "uniform_snub_cube_twist": "16.46756040038636 degrees; unrelated Tribonacci-root formula, excluded from this panel/phi derivation",
        },
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    result = audit(ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if result["status"] != "PASS":
        raise SystemExit("T302 panel/phase/phi audit failed")

if __name__ == "__main__":
    main()
