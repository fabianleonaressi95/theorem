import numpy as np

from src.soccerball_q6_common_refinement import (
    soccerball_q6_common_refinement_report,
)


def test_common_refinement_covers_every_soccerball_triangle():
    report = soccerball_q6_common_refinement_report()
    assert report["source_vertices"] == 60
    assert report["source_faces"] == 32
    assert report["source_face_histogram"] == {"5": 12, "6": 20}
    assert report["source_triangles_after_face_fan_triangulation"] == 116
    assert len(report["diagonal_freudenthal_tetrahedra"]) == 6
    assert report["all_mapped_points_inside_diagonal_unit_cube"] is True
    assert report["positive_triangle_tetrahedron_intersections"] > 0
    assert report["all_source_triangles_covered"] is True
    assert report["max_parameter_area_partition_error"] < 1e-9
    assert len(report["per_triangle_coverage"]) == 116
    assert report["common_polyhedral_refinement_exists"] is True
    assert report["barycentric_subdivision_yields_compatible_simplicial_refinement"] is True
    assert report["soccerball_surface_is_subcomplex_after_common_refinement"] is True
    assert report["refinement_is_a_subdivision_of_K1_freudenthal_triangulation"] is True
    assert report["is_subcomplex_of_original_cubical_2_skeleton"] is False
    assert report["connection_pullback_defined"] is False
    for item in report["per_triangle_coverage"]:
        assert np.isclose(item["parameter_area_sum"], 0.5, atol=1e-9)
