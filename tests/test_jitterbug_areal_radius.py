import math

from scripts.audits.jitterbug_areal_radius import (
    audit_jitterbug_areal_radius,
    vertex_radius_ratio,
)


def test_vertex_radius_reduces_to_known_polyhedral_checkpoints():
    assert math.isclose(vertex_radius_ratio(math.pi / 3), 1 / math.sqrt(2), rel_tol=1e-12)
    assert math.isclose(vertex_radius_ratio(0), 1.0, rel_tol=1e-12)


def test_icosahedral_checkpoint_matches_unit_edge_circumradius():
    result = audit_jitterbug_areal_radius()
    checkpoint = result["icosahedron_checkpoint"]
    assert math.isclose(
        checkpoint["radius_ratio_from_kinematics"],
        checkpoint["radius_ratio_reference"],
        rel_tol=1e-12,
    )
    assert math.isclose(checkpoint["gamma_degrees"], 22.23875609, abs_tol=1e-6)


def test_face_centre_displacement_is_not_vertex_radius():
    result = audit_jitterbug_areal_radius()
    assert result["face_centre_displacement_V_over_edge"]["warning"].startswith("not the vertex")
    assert result["frolov_throat_conditions"]["status"] == "OPEN"
