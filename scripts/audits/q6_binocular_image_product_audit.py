#!/usr/bin/env python3
"""Audit ambient Q6 product states versus the sampled common-input image.

Uses only the Python standard library. The source grid counts are read from
VESICA_BINARY_COMPLETION.json and remain NUMERIC, not continuous theorems.
"""
import json
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "audits" / "VESICA_BINARY_COMPLETION.json"
OUTPUT = ROOT / "audits" / "Q6_BINOCULAR_IMAGE_PRODUCT_AUDIT.json"

data = json.loads(SOURCE.read_text())
c1 = data["results"]["C1_sphere"]
left = c1["per_eye"]["L"]["patterns_realized"]
right = c1["per_eye"]["R"]["patterns_realized"]
joint = c1["joint_pairs"]["realized_on_grid"]

# Every possible 3-bit label in each channel.
F23 = list(product((0, 1), repeat=3))
ambient_pairs = list(product(F23, F23))
ambient_q6 = list(product((0, 1), repeat=6))

assert len(F23) == 8
assert left == 8 and right == 8
assert len(ambient_pairs) == 8 * 8 == 64
assert len(ambient_q6) == 64
assert len(set(ambient_pairs)) == 64
assert all(a + b in ambient_q6 for a, b in ambient_pairs)
assert joint == 12
assert 0 < joint < len(ambient_pairs)

result = {
    "schema": "Q6_BINOCULAR_IMAGE_PRODUCT_AUDIT_v1",
    "execution_status": "REPRODUCIBLE_FINITE_AUDIT",
    "source": "audits/VESICA_BINARY_COMPLETION.json",
    "encoding": "C1_sphere",
    "ambient_product": {
        "left_labels": len(F23),
        "right_labels": len(F23),
        "cartesian_pairs": len(ambient_pairs),
        "six_bit_states": len(ambient_q6),
        "status": "EXACT",
    },
    "common_input_grid": {
        "grid_points": data["grid"]["n_points"],
        "left_marginal_patterns": left,
        "right_marginal_patterns": right,
        "joint_pairs_observed": joint,
        "ambient_states": len(ambient_pairs),
        "coverage_fraction": joint / len(ambient_pairs),
        "status": "NUMERIC_GRID_ONLY",
    },
    "logical_distinction": {
        "product_domain_surjectivity": "EXACT_IF_BOTH_COMPONENT_MAPS_SURJECTIVE",
        "common_input_surjectivity": "OPEN",
        "eye_specificity_implies_joint_surjectivity": False,
        "marginal_8x8_implies_common_image_64": False,
    },
    "claims_not_made": [
        "The common-input binocular map is surjective onto all 64 Q6 states.",
        "The 12/64 grid coverage is a theorem about the continuous domain.",
        "Independent left/right inputs are physiologically established.",
    ],
}
OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps(result, indent=2, sort_keys=True))
