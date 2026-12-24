from fractions import Fraction as F
from scripts.groebner_sphere_ideals import (
    IdealQXYZ, add, constant, format_polynomial, groebner_basis,
    sphere_polynomial, variable,
)

def test_groebner_basis_reduces_linear_ideal_exactly():
    x = variable(0, 3)
    y = variable(1, 3)
    z = variable(2, 3)
    I = IdealQXYZ(3, (
        add(x, constant(-1, 3)),
        add(y, constant(-2, 3)),
        z,
    ))
    G = I.groebner()
    assert len(G) == 3
    assert {format_polynomial(f) for f in G} == {'1*x + -1', '1*y + -2', '1*z'}

def test_two_unit_spheres_intersection_is_exact_circle_ideal():
    s1 = IdealQXYZ(3, (sphere_polynomial((F(0), F(0), F(0)), F(1)),))
    s2 = IdealQXYZ(3, (sphere_polynomial((F(1), F(0), F(0)), F(1)),))
    G = s1.intersection_variety_basis(s2)
    rendered = {format_polynomial(f) for f in G}
    assert '1*x + -1/2' in rendered
    assert '1*y^2 + 1*z^2 + -3/4' in rendered

def test_sphere_and_oblique_plane_intersection():
    sphere = sphere_polynomial((F(0), F(0), F(0)), F(2))
    z = variable(2, 3)
    plane = add(z, constant(-1, 3))
    I = IdealQXYZ(3, (sphere,)).sum(IdealQXYZ(3, (plane,)))
    G = {format_polynomial(f) for f in I.groebner()}
    assert '1*z + -1' in G
    assert '1*x^2 + 1*y^2 + -3' in G

def test_zero_ideal_and_unit_ideal_edge_cases():
    zero = IdealQXYZ(3, ())
    unit = IdealQXYZ(3, (constant(1, 3),))
    assert zero.groebner() == []
    assert unit.groebner() == [{(0, 0, 0): F(1)}]


def test_ideal_intersection_of_coordinate_hyperplanes_is_product_ideal():
    x = variable(0, 2)
    y = variable(1, 2)
    I = IdealQXYZ(2, (x,))
    J = IdealQXYZ(2, (y,))
    result = I.ideal_intersection(J)
    assert {format_polynomial(f, ("x", "y")) for f in result.groebner()} == {
        "1*x*y"
    }


def test_nonprincipal_ideal_intersection_by_elimination():
    x = variable(0, 3)
    y = variable(1, 3)
    z = variable(2, 3)
    I = IdealQXYZ(3, (x, y))
    J = IdealQXYZ(3, (x, z))
    result = I.ideal_intersection(J)
    rendered = {format_polynomial(f) for f in result.groebner()}
    assert rendered == {"1*x", "1*y*z"}


def test_ideal_intersection_unit_and_zero_edge_cases():
    zero = IdealQXYZ(2, ())
    unit = IdealQXYZ(2, (constant(1, 2),))
    x_ideal = IdealQXYZ(2, (variable(0, 2),))
    assert zero.ideal_intersection(x_ideal).groebner() == []
    assert unit.ideal_intersection(x_ideal).groebner() == x_ideal.groebner()
