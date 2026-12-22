#!/usr/bin/env python3
"""Exact finite audit of two independently parameterized eight-sector circles.

This is an abstract product-circle construction, not a physiological or
Vesica common-input surjectivity claim. Standard library only.
"""
import json
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "audits" / "Q6_TWO_CIRCLE_INDEPENDENT_INPUT_AUDIT.json"

def bits(k):
    return ((k >> 2) & 1, (k >> 1) & 1, k & 1)

left_labels = [bits(k) for k in range(8)]
right_labels = [bits(k) for k in range(8)]
product_states = [bits(i) + bits(j) for i, j in product(range(8), range(8))]

assert len(set(left_labels)) == 8
assert len(set(right_labels)) == 8
assert len(product_states) == 64
assert len(set(product_states)) == 64
assert set(product_states) == set(product((0, 1), repeat=6))

result = {
    "schema": "Q6_TWO_CIRCLE_INDEPENDENT_INPUT_AUDIT_v1",
    "geometry": {
        "left": "C_L(theta_L)=(cos(theta_L), sin(theta_L))",
        "right": "C_R(theta_R)=(cos(theta_R), sin(theta_R))",
        "domain": "S1 x S1 (product torus)",
        "independent_parameters": ["theta_L", "theta_R"],
        "sector_partition": "8 half-open arcs per circle",
        "sector_label": "3-bit binary expansion of k in {0,...,7}",
    },
    "exact_counts": {
        "left_labels": len(left_labels),
        "right_labels": len(right_labels),
        "product_cells": len(product_states),
        "distinct_Q6_states": len(set(product_states)),
        "status": "EXACT_CONSTRUCTION",
    },
    "limitations": [
        "The eight-sector code is an explicit abstract encoding, not a derived neural code.",
        "No identification of these circles with the original Vesica/Vieth-Muller geometry is proved.",
        "No physiological independence of the two channels is established.",
        "This does not change the C1 common-input grid result (12 of 64 observed pairs).",
    ],
    "epistemic_status": {
        "abstract_product_circle_partition": "EXACT_CONSTRUCTION",
        "physical_optical_realization": "OPEN",
        "physiological_independence": "OPEN",
        "common_input_vesica_surjectivity": "OPEN",
    },
}
OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps(result, indent=2, sort_keys=True))
