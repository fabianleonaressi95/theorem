from fractions import Fraction as F

import pytest

from scripts.sphere_family_real_demo import (
    Sphere3, analyze_sphere_family, sample_circle_octants, sphere_intersection,
)


def test_two_unit_spheres_have_exact_circle_and_four_strict_octants():
    a = Sphere3((F(0), F(0), F(0)), F(1), "A")
    b = Sphere3((F(1), F(0), F(0)), F(1), "B")
    section = sphere_intersection(a, b)
    assert section.classification == "circle"
    assert section.center == (F(1, 2), F(0), F(0))
    assert section.radius_squared == F(3, 4)
    audit = sample_circle_octants(section, 2048)
    assert set(audit.octants_found) == {"+-+", "+--", "+++", "++-"}
    assert audit.status == "NUMERIC_WITNESSES_ONLY"


def test_exact_tangency_and_empty_intersection():
    unit = Sphere3((F(0), F(0), F(0)), F(1))
    tangent = Sphere3((F(2), F(0), F(0)), F(1))
    separated = Sphere3((F(3), F(0), F(0)), F(1))
    assert sphere_intersection(unit, tangent).classification == "tangent"
    assert sphere_intersection(unit, separated).classification == "empty"


def test_concentric_cases():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    same = Sphere3((F(0), F(0), F(0)), F(1))
    other = Sphere3((F(0), F(0), F(0)), F(2))
    assert sphere_intersection(a, same).classification == "coincident"
    assert sphere_intersection(a, other).classification == "concentric_disjoint"


def test_family_analyzer_visits_all_pairs():
    spheres = (
        Sphere3((F(0), F(0), F(0)), F(1), "A"),
        Sphere3((F(1), F(0), F(0)), F(1), "B"),
        Sphere3((F(0), F(1), F(0)), F(1), "C"),
    )
    result = analyze_sphere_family(spheres, samples=512)
    assert len(result) == 3
    assert all(item["section"].classification == "circle" for item in result)


def test_rejects_non_circle_octant_sampling():
    a = Sphere3((F(0), F(0), F(0)), F(1))
    b = Sphere3((F(2), F(0), F(0)), F(1))
    with pytest.raises(ValueError):
        sample_circle_octants(sphere_intersection(a, b))
