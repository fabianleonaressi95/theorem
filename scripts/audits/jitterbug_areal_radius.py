#!/usr/bin/env python3
"""Derive the Jitterbug vertex circumradius from Gray's ellipse kinematics.

Gray distinguishes the triangle rotation gamma about the V-axis from the
ellipse sweep theta about the X-axis. The source gives
  cos(theta)=sqrt(3) cos(gamma)/sqrt(1+2 cos(gamma)^2),
  Y=EL sin(theta)/sqrt(3-2 cos(theta)^2),
  Z=EL cos(theta)/sqrt(3-2 cos(theta)^2).
Thus the vertex's distance from the ellipse centre is sqrt(Y^2+Z^2).
This is a circumradius for the symmetric 12-vertex Jitterbug configurations,
not the face-centre displacement V(gamma).
"""
from __future__ import annotations

import json
import math


def vertex_radius_ratio(gamma: float) -> float:
    """r_vertex/EL, with gamma in radians."""
    c2 = math.cos(gamma) ** 2
    return math.sqrt((1.0 + 2.0 * c2) / 3.0)


def vertex_radius_derivative_ratio(gamma: float) -> float:
    """d(r_vertex/EL)/d gamma."""
    c = math.cos(gamma)
    s = math.sin(gamma)
    return -2.0 * s * c / math.sqrt(3.0 * (1.0 + 2.0 * c * c))


def audit_jitterbug_areal_radius(samples: int = 121) -> dict:
    if samples < 3:
        raise ValueError("samples must be at least 3")
    lo, hi = -math.pi / 3.0, math.pi / 3.0
    grid = [lo + (hi - lo) * i / (samples - 1) for i in range(samples)]
    radii = [vertex_radius_ratio(g) for g in grid]
    # The icosahedron checkpoint circumradius for unit edge length.
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    r_ico = math.sqrt(10.0 + 2.0 * math.sqrt(5.0)) / 4.0
    # Solve r^2=(1+2 cos^2 gamma)/3 on the physical interval [0,pi/3].
    cos2 = (3.0 * r_ico * r_ico - 1.0) / 2.0
    gamma_ico = math.acos(math.sqrt(cos2))
    r_ico_from_gamma = vertex_radius_ratio(gamma_ico)
    # Gray's face-centre displacement is a different quantity.
    face_centre_at_ve = math.sqrt(2.0 / 3.0)
    face_centre_at_octa = math.sqrt(2.0 / 3.0) * 0.5
    return {
        "status": "EXACT_SYMBOLIC_REDUCTION_NUMERICALLY_SAMPLED",
        "source_parameter": "gamma, triangle rotation about V-axis (not theta)",
        "source_range_radians": [-math.pi / 3.0, math.pi / 3.0],
        "vertex_circumradius_over_edge_length": (
            "sqrt((1 + 2*cos(gamma)^2)/3)"
        ),
        "vertex_spherical_section_area_over_edge_length_squared": (
            "(4*pi/3)*(1 + 2*cos(gamma)^2)"
        ),
        "derivative_radius_over_edge_length": (
            "-2*sin(gamma)*cos(gamma)/sqrt(3*(1+2*cos(gamma)^2))"
        ),
        "octahedron_endpoint_radius_over_edge": vertex_radius_ratio(math.pi / 3.0),
        "vector_equilibrium_radius_over_edge": vertex_radius_ratio(0.0),
        "icosahedron_checkpoint": {
            "unit_edge_circumradius_exact": "sqrt(10+2*sqrt(5))/4",
            "gamma_radians": gamma_ico,
            "gamma_degrees": math.degrees(gamma_ico),
            "radius_ratio_from_kinematics": r_ico_from_gamma,
            "radius_ratio_reference": r_ico,
            "absolute_residual": abs(r_ico_from_gamma-r_ico),
        },
        "face_centre_displacement_V_over_edge": {
            "formula": "sqrt(2/3)*cos(gamma)",
            "at_vector_equilibrium": face_centre_at_ve,
            "at_octahedron_endpoint": face_centre_at_octa,
            "warning": "not the vertex circumradius or areal radius",
        },
        "sampled_radius_min": min(radii),
        "sampled_radius_max": max(radii),
        "sample_count": samples,
        "frolov_throat_conditions": {
            "required": ["r(0)=b", "dr/dl(0)=0", "d2r/dl2(0)>0", "alpha(l)>0"],
            "status": "OPEN",
            "reason": (
                "The mechanical gamma-profile has its maximum at gamma=0 and "
                "its minima at gamma=+/-pi/3. It does not by itself specify a "
                "smooth two-sided proper-radial throat or a lapse alpha(l)."
            ),
        },
        "scope_limit": (
            "The area 4*pi*r_vertex^2 is the area of the sphere through the "
            "symmetric Jitterbug vertices. It is not the polyhedral surface "
            "area, nor a derived wormhole spatial section."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit_jitterbug_areal_radius(), indent=2, sort_keys=True))
