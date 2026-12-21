#!/usr/bin/env python3
"""T301 exact bridge audit: snub-cube records and Stachel/Jessen landmarks."""
from fractions import Fraction
from audits.t276e_stachel_quadratic_audit import (
    jessen_vertex_orientation_certificate, jessen_vertex_similarity_certificate,
    stachel_shape_ratio, stachel_tau_landmark, stachel_a13_landmark,
)

SNUB_PATTERNS = ("010101010101", "101010101010")
SOLIDS = {
    "octahedron": (6, 12, 8), "icosahedron": (12, 30, 20),
    "cuboctahedron": (12, 24, 14), "snub_cube": (24, 60, 38),
    "rhombicuboctahedron": (24, 48, 26), "jessen_icosahedron": (12, 30, 20),
}

def euler_characteristic(f_vector):
    v, e, f = f_vector
    return v - e + f

def audit():
    jessen = {
        "t_1_3": {
            "shape_ratio": str(stachel_shape_ratio(Fraction(1, 3))),
            "orientation": jessen_vertex_orientation_certificate(Fraction(1, 3)),
            "vertex_similarity": jessen_vertex_similarity_certificate(Fraction(1, 3)),
            "tau": stachel_tau_landmark(Fraction(1, 3)),
            "a13": list(stachel_a13_landmark(Fraction(1, 3))[0]),
            "a13_squared_norm": str(stachel_a13_landmark(Fraction(1, 3))[1]),
        },
        "t_2_3": {
            "shape_ratio": str(stachel_shape_ratio(Fraction(2, 3))),
            "orientation": jessen_vertex_orientation_certificate(Fraction(2, 3)),
            "vertex_similarity": jessen_vertex_similarity_certificate(Fraction(2, 3)),
            "tau": stachel_tau_landmark(Fraction(2, 3)),
            "a13": list(stachel_a13_landmark(Fraction(2, 3))[0]),
            "a13_squared_norm": str(stachel_a13_landmark(Fraction(2, 3))[1]),
        },
    }
    assert jessen["t_1_3"]["orientation"] == "direct"
    assert jessen["t_2_3"]["orientation"] == "reflected"
    assert all(x["vertex_similarity"] for x in jessen.values())
    assert all(x["shape_ratio"] == "2" for x in jessen.values())
    counts = {
        name: {"V": v, "E": e, "F": f, "euler": euler_characteristic((v, e, f))}
        for name, (v, e, f) in SOLIDS.items()
    }
    assert all(row["euler"] == 2 for row in counts.values())
    return {
        "certificate": "T301_SNUB_JESSEN_Q6_ATLAS",
        "status": "PASS_EXACT_LANDMARKS_WITH_GLOBAL_BRIDGES_OPEN",
        "solid_counts": counts,
        "snub_cube": {
            "chiral_incidence_patterns_from_T156": list(SNUB_PATTERNS),
            "pattern_count": 2, "incidence_status": "EXACT_CERTIFICATE_IN_T156",
            "metric_similarity_to_fixed_vertex_split": "OBSTRUCTED_IN_T241",
            "chiral_map_classification": "OPEN", "q6_left_right_chirality_intertwiner": "OPEN",
        },
        "jessen": {
            "branch": ["cuboctahedron", "jessen_icosahedron", "octahedron"],
            "vertex_shape_ratio": "2", "landmarks": jessen,
            "full_20_face_rigid_linkage_identity": "OPEN",
            "jessen_monodromy": "OPEN", "dihedral_and_panel_angle_identification": "OPEN",
        },
        "q6": {
            "carrier": "F_2^3 x F_2^3", "state_count": 64,
            "fano_partition": "1 + 7_L + 7_R + 49",
            "left_right_exchange_is_an_abstract_involution": True,
            "snub_chirality_realization_by_that_exchange": "OPEN",
            "vesica_continuous_realization": "OPEN",
            "mobius_torus_600_cell_intertwiners": "OPEN",
        },
        "epistemic": {
            "EXACT_CERTIFICATE": [
                "solid_counts_and_euler", "T156_alternating_snub_incidence_patterns",
                "T276E_t_1_3_direct_Jessen_vertex_similarity",
                "T276E_t_2_3_reflected_Jessen_vertex_similarity", "Stachel_tau_and_a13_landmarks",
            ],
            "CONDITIONAL": [
                "interpretation_of_the_two_patterns_as_geometric_enantiomorphs",
                "identification_of_Stachel_sectors_with_Jessen_faces",
            ],
            "OPEN": [
                "full_Jessen_rigid_linkage_identity", "continuous_extended_Jitterbug_motion",
                "Q6_chirality_intertwiner", "Vesica_Mobius_torus_600_cell_global_bridge",
            ],
            "PROVED": [],
        },
        "scope": "finite exact vertex/parameter and f-vector checks; no continuous motion or physical identification claimed",
    }

if __name__ == "__main__":
    import json
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    print("T301 snub/Jessen/Q6 atlas audit: PASS")
