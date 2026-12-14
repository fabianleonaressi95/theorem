from fractions import Fraction
from scripts.sphere_three_geometries import (
    Dual, PadicBall, PrincipalIdealQx, common_rational_roots_from_linear_ideals,
    dual_sphere_residual, poly_gcd, vp_rational,
)

def test_dual_number_first_order_product_and_standard_part():
    eps = Dual(0, 1)
    assert eps * eps == Dual(0, 0)
    x = Dual(3, 2)
    assert x * x == Dual(9, 12)
    assert x.standard_part() == 3

def test_dual_sphere_residual_keeps_first_order_term():
    residual = dual_sphere_residual(Dual(2, 1), Dual(0), Dual(2))
    assert residual == Dual(0, 4)

def test_p_adic_valuation_and_ball_nesting():
    assert vp_rational(Fraction(25, 6), 5) == 2
    outer = PadicBall(Fraction(0), 1, 5)
    inner = PadicBall(Fraction(5), 2, 5)
    assert outer.contains(Fraction(5))
    assert outer.relation(inner) == 'other_inside_self'
    disjoint = PadicBall(Fraction(1), 2, 5)
    assert outer.relation(disjoint) == 'disjoint'

def test_principal_ideal_sum_and_common_zero_locus():
    f = PrincipalIdealQx((Fraction(-1), Fraction(1), Fraction(1)))
    g = PrincipalIdealQx((Fraction(-1), Fraction(1)))
    assert poly_gcd(f.generator, g.generator) == (Fraction(-1), Fraction(1))
    assert f.intersection_variety_generator(g) == (Fraction(-1), Fraction(1))
    assert common_rational_roots_from_linear_ideals([f, g]) == 1

def test_ideal_backend_handles_disjoint_zero_loci():
    a = PrincipalIdealQx((Fraction(0), Fraction(1)))
    b = PrincipalIdealQx((Fraction(-1), Fraction(1)))
    assert a.intersection_variety_generator(b) == (Fraction(1),)
    assert common_rational_roots_from_linear_ideals([a, b]) is None