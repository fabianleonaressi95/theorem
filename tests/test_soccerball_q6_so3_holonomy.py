import numpy as np

from src.soccerball_q6_so3_holonomy import (
    soccerball_so3_regge_holonomy_report,
)


def test_face_dual_so3_holonomy_recovers_regge_defect():
    report = soccerball_so3_regge_holonomy_report()
    assert report["source_vertices"] == 60
    assert report["source_faces"] == 32
    assert report["source_edges"] == 90
    assert report["dual_graph_vertices"] == 32
    assert report["dual_graph_links"] == 90
    assert len(report["vertex_holonomies"]) == 60
    assert report["max_so3_holonomy_angle_error"] < 1e-6
    assert report["max_so3_orthogonality_error"] < 1e-10
    assert report["min_so3_determinant"] > 0.999999
    assert report["max_so3_determinant"] < 1.000001
    assert report["min_fixed_axis_alignment"] > 0.999
    assert report["connection_is_defined_on_q6_ambient_edges"] is False
    assert report["ambient_q6_extension_defined"] is False
