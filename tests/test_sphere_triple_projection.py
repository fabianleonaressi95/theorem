from fractions import Fraction as F

import pytest

from scripts.sphere_family_real_demo import Sphere3, sphere_intersection
from scripts.sphere_triple_projection import (
    analyze_pair_projections, analyze_triples, project_circle,
    triple_sphere_intersection,
)


def test_three_unit_spheres_have_two_exact_quadratic_surd_points():
    a = Sphere3((F(0), F(0), F(0)), F(1), "A")
    b = Sphere3((F(1), F(0), F(0)), F(1), "B")
    c = Sphere3((F(0), F(1), F(0)), F(1), "C")
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "two_points"
    assert result.discriminant == F(2)
    p, q = result.points
    for point in (p, q):
        assert point[0].a == F(1, 2) and point[0].b == 0
        assert point[1].a == F(1, 2) and point[1].b == 0
        assert point[2].a == 0 and abs(point[2].b) == F(1, 2)
        assert point[2].d == F(2)


def test_three_spheres_tangent_at_one_point():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(0), F(3, 4), F(0)), F(5, 4))
    c = Sphere3((F(0), F(0), F(3, 4)), F(1, 4))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "tangent_point"
    assert len(result.points) == 1
    assert tuple(x.a for x in result.points[0]) == (F(0), F(0), F(1))


def test_three_spheres_have_no_common_real_point():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(1), F(0), F(0)), F(1))
    c = Sphere3((F(0), F(1), F(0)), F(10))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "empty"
    assert result.discriminant < 0


def test_parallel_distinct_radical_planes_mean_empty_intersection():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(1), F(0), F(0)), F(1))
    c = Sphere3((F(2), F(0), F(0)), F(1))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "empty"
    assert result.degeneracy == "parallel_distinct_radical_planes"


def test_coincident_radical_planes_give_a_circle():
    a = Sphere3((F(0), F(0), F(0)), F(12))
    b = Sphere3((F(5), F(0), F(0)), F(13))
    c = Sphere3((F(9), F(0), F(0)), F(15))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "circle"
    assert result.degeneracy == "coincident_radical_planes"
    assert result.component.center == (F(0), F(0), F(0))
    assert result.component.radius_squared == F(144)


def test_coincident_radical_plane_tangent_to_sphere_gives_point():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(2), F(0), F(0)), F(1))
    c = Sphere3((F(3), F(0), F(0)), F(2))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "tangent_point"
    assert result.degeneracy == "coincident_radical_planes"
    assert tuple(x.a for x in result.points[0]) == (F(1), F(0), F(0))


def test_one_trivial_radical_equation_is_resolved_not_left_generic():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(0), F(0), F(0)), F(1))
    c = Sphere3((F(2), F(0), F(0)), F(1))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "tangent_point"
    assert result.degeneracy == "one_trivial_radical_equation"


def test_zero_normal_with_nonzero_rhs_is_inconsistent():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(0), F(0), F(0)), F(2))
    c = Sphere3((F(1), F(0), F(0)), F(1))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "empty"
    assert result.degeneracy == "zero_normal_inconsistent"


def test_all_three_coincident_spheres_return_sphere_component():
    a = Sphere3((F(0), F(0), F(0)), F(2))
    b = Sphere3((F(0), F(0), F(0)), F(2))
    c = Sphere3((F(0), F(0), F(0)), F(2))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "sphere"
    assert result.degeneracy == "all_three_spheres_coincident"


def test_coincident_radical_plane_can_miss_the_sphere():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(0), F(0), F(0)), F(1))
    c = Sphere3((F(4), F(0), F(0)), F(1))
    result = triple_sphere_intersection(a, b, c)
    assert result.classification == "empty"
    assert result.degeneracy == "one_trivial_radical_equation"


def test_projected_pair_circle_as_exact_segment_or_ellipse():
    a = Sphere3((F(0), F(0), F(0)), F(1), "A")
    b = Sphere3((F(1), F(0), F(0)), F(1), "B")
    circle = sphere_intersection(a, b)
    xy = project_circle(circle, "xy")
    yz = project_circle(circle, "yz")
    assert xy.classification == "segment"
    assert xy.center == (F(1, 2), F(0))
    assert xy.segment_line == (F(1), F(0))
    assert xy.radius_squared == F(3, 4)
    assert yz.classification == "ellipse"
    assert yz.quadratic == (F(1), F(0), F(1))


def test_oblique_circle_projection_has_exact_ellipse_coefficients():
    a = Sphere3((F(0), F(0), F(0)), F(2), "A")
    b = Sphere3((F(1), F(1), F(1)), F(2), "B")
    circle = sphere_intersection(a, b)
    projection = project_circle(circle, "xy")
    assert projection.classification == "ellipse"
    assert projection.center == (F(1, 2), F(1, 2))
    assert projection.quadratic == (F(2), F(1), F(2))
    assert projection.radius_squared == F(13, 4)


def test_family_triple_and_projection_analyzers():
    spheres = (
        Sphere3((F(0), F(0), F(0)), F(1), "A"),
        Sphere3((F(1), F(0), F(0)), F(1), "B"),
        Sphere3((F(0), F(1), F(0)), F(1), "C"),
    )
    triples = analyze_triples(spheres)
    projections = analyze_pair_projections(spheres)
    assert len(triples) == 1
    assert triples[0]["intersection"].classification == "two_points"
    assert len(projections) == 3
