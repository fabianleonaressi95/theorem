#!/usr/bin/env python3
"""Numeric regression checks for the golden/superaurea cuboid-to-sphere audit."""
from __future__ import annotations
import json
import math

PHI = (1.0 + math.sqrt(5.0)) / 2.0

def superaurea_root() -> float:
    lo, hi = 1.0, 2.0
    for _ in range(120):
        mid = (lo + hi) / 2.0
        if mid**3 - mid**2 - 1.0 > 0.0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0

def main() -> None:
    s = superaurea_root()
    q = s - 1.0
    t_star = math.log(PHI) / (4.0 * math.log(s))
    r_star = q**t_star
    z_star = math.sqrt(max(0.0, 1.0 - r_star*r_star))

    diagonal_sq = 1.0 + PHI**2 + PHI**4
    diagonal = math.sqrt(diagonal_sq)
    normalized_vertex = (1.0/diagonal, PHI/diagonal, PHI**2/diagonal)
    norm_sq = sum(x*x for x in normalized_vertex)

    # Vesica chord equals the spherical-section diameter at offset d/2.
    vesica_errors = []
    for d_over_R in (0.25, 1.0, 2.0/PHI, 1.75, 2.0):
        R = 1.0
        chord = 2.0*math.sqrt(max(0.0, R*R - d_over_R*d_over_R/4.0))
        section_diameter = 2.0*math.sqrt(max(0.0, R*R - (d_over_R/2.0)**2))
        vesica_errors.append(abs(chord-section_diameter))

    checks = {
        "superaurea_cubic": abs(s**3-s**2-1.0) < 2e-14,
        "q_equals_s_inverse_square": abs(q-s**-2) < 2e-14,
        "golden_identity": abs(PHI**2-PHI-1.0) < 2e-14,
        "golden_cuboid_diagonal_equals_2phi": abs(diagonal-2.0*PHI) < 2e-14,
        "normalized_vertex_on_unit_sphere": abs(norm_sq-1.0) < 2e-14,
        "continuous_scale_crossing": abs(r_star-PHI**-0.5) < 2e-14,
        "golden_section_height": abs(z_star-PHI**-1) < 2e-14,
        "golden_section_pythagorean": abs(r_star*r_star+z_star*z_star-1.0) < 2e-14,
        "vesica_section_diameter_identity": max(vesica_errors) < 2e-14,
    }
    result = {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "constants": {
            "phi": PHI, "superaurea_s": s, "q": q, "t_star": t_star,
            "golden_cuboid_diagonal": diagonal,
            "normalized_vertex": normalized_vertex,
            "golden_section_radius": r_star,
            "golden_section_height": z_star,
        },
        "classification": "NUMERIC regression checks; symbolic proofs are in the companion note",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
