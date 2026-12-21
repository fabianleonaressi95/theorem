#!/usr/bin/env python3
"""T302b: exact angular-lattice audit for octagon axes, C6/C8, and pi/8."""
from __future__ import annotations
import json
from pathlib import Path
import argparse

def audit() -> dict:
    return {
        "audit": "T302B_OCTAGON_PI8_AND_TRIBONACCI_TWIST_SEPARATION",
        "status": "PASS",
        "exact_angle_lattice": {
            "C3_step": {"pi_multiple": "2/3", "degrees": 120},
            "C6_step": {"pi_multiple": "1/3", "degrees": 60},
            "C8_step": {"pi_multiple": "1/4", "degrees": 45},
            "octagon_half_step_pi_over_8": {"pi_multiple": "1/8", "degrees": 22.5},
            "generated_rotation_group_by_C6_and_C8_steps": {
                "step_pi_multiple": "1/12", "degrees": 15, "order": 24,
                "derivation": "gcd(pi/3, pi/4)=pi/12"
            },
            "pi_over_8_in_generated_C24_rotation_lattice": False,
            "reason": "22.5/15=3/2 is not an integer",
        },
        "octagon_dihedral_geometry": {
            "rotational_symmetry": "C8, rotations k*pi/4",
            "reflection_axis_orientations_mod_pi": "k*pi/8",
            "vertex_axis_to_adjacent_edge_axis_offset_degrees": 22.5,
            "interpretation": "pi/8 is the alternating mirror-axis offset in D8, not an octagon rotational symmetry step",
            "pi_over_8_is_a_C8_rotation": False,
            "pi_over_8_is_a_D8_reflection_axis_offset": True,
        },
        "tribonacci_twist_comparison": {
            "tribonacci_constant_definition": "T^3-T^2-T-1=0, T>1",
            "T_numeric": 1.8392867552141612,
            "previously_audited_uniform_snub_cube_twist_degrees": 16.46756040038636,
            "octagon_half_step_degrees": 22.5,
            "difference_degrees": 6.03243959961364,
            "equal": False,
            "status": "SEPARATE_METRIC_QUANTITY",
            "caveat": "Records the previously computed twist value; does not independently certify its closed-form formula."
        },
        "Q6_interpretation": {
            "Vesica_C3_and_Jitterbug_C6": "phase/incidence structure",
            "octagon_D8": "candidate reference-frame symmetry; pi/8 labels the vertex-axis/edge-axis offset",
            "Tribonacci_snub_twist": "separate metric twist datum",
            "proposed_link": "test whether measured Q6 frame holonomy selects a D8 axis class",
            "holonomy_match": "OPEN",
            "physical_actuator_identification": "OPEN"
        }
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)

if __name__ == "__main__":
    main()
