"""Emit explicit exact rational midpoint coefficients and n=2..5 edge-star ranks."""
import json

from scripts.audit_q6_whitney_nested_transfer import (
    exact_edge_star_orbit_certificates,
    exact_midpoint_row_coefficients,
)

report = {
    "exact_midpoint_row_coefficients": exact_midpoint_row_coefficients(),
    "exact_edge_star_refinement_sweep": [
        exact_edge_star_orbit_certificates(n, 3) for n in (2, 3, 4, 5, 6, 7, 8)
    ],
}
print(json.dumps(report, indent=2))
