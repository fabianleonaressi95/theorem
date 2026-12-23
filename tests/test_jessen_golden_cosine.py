"""Exact Q(sqrt(5)) checks for Stachel's transformation cosine landmarks."""
from fractions import Fraction
import unittest


Q5 = tuple[Fraction, Fraction]  # a + b*sqrt(5)


def q(a=0, b=0):
    return (Fraction(a), Fraction(b))


def add(x: Q5, y: Q5) -> Q5:
    return (x[0] + y[0], x[1] + y[1])


def sub(x: Q5, y: Q5) -> Q5:
    return (x[0] - y[0], x[1] - y[1])


def mul(x: Q5, y: Q5) -> Q5:
    return (x[0] * y[0] + 5 * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def div(x: Q5, y: Q5) -> Q5:
    norm = y[0] * y[0] - 5 * y[1] * y[1]
    if norm == 0:
        raise ZeroDivisionError("zero norm in Q(sqrt(5))")
    numerator = mul(x, (y[0], -y[1]))
    return (numerator[0] / norm, numerator[1] / norm)


def stachel_cos2(t: Q5) -> Q5:
    two = q(2)
    three = q(3)
    numerator_base = sub(two, mul(three, t))
    numerator = mul(numerator_base, numerator_base)
    ell2 = add(sub(mul(three, mul(t, t)), mul(three, t)), q(1))
    return div(numerator, mul(q(4), ell2))


def stachel_sin2(t: Q5) -> Q5:
    return sub(q(1), stachel_cos2(t))


def shape_parameter_low(r: Q5) -> Q5:
    return div(q(1), add(q(1), r))


def shape_parameter_high(r: Q5) -> Q5:
    return div(r, add(q(1), r))


def shape_cos2_low(r: Q5) -> Q5:
    numerator_base = sub(mul(q(2), r), q(1))
    numerator = mul(numerator_base, numerator_base)
    denominator_base = add(sub(mul(r, r), r), q(1))
    return div(numerator, mul(q(4), denominator_base))


def shape_cos2_high(r: Q5) -> Q5:
    numerator_base = sub(q(2), r)
    numerator = mul(numerator_base, numerator_base)
    denominator_base = add(sub(mul(r, r), r), q(1))
    return div(numerator, mul(q(4), denominator_base))


class GoldenCosineTests(unittest.TestCase):
    def test_inverse_phi_landmark(self):
        t = q(Fraction(-1, 2), Fraction(1, 2))
        self.assertEqual(stachel_cos2(t), q(Fraction(7, 16), Fraction(-3, 16)))
        self.assertEqual(stachel_sin2(t), q(Fraction(9, 16), Fraction(3, 16)))

    def test_inverse_phi_squared_landmark(self):
        t = q(Fraction(3, 2), Fraction(-1, 2))
        self.assertEqual(stachel_cos2(t), q(Fraction(5, 8)))
        self.assertEqual(stachel_sin2(t), q(Fraction(3, 8)))

    def test_jessen_parameters_are_not_golden_landmarks(self):
        self.assertEqual(stachel_cos2(q(Fraction(1, 3))), q(Fraction(3, 4)))
        self.assertEqual(stachel_cos2(q(Fraction(2, 3))), q(0))
        self.assertEqual(stachel_sin2(q(Fraction(1, 3))), q(Fraction(1, 4)))
        self.assertEqual(stachel_sin2(q(Fraction(2, 3))), q(1))

    def test_shape_ratio_parameterization_connects_golden_and_jessen(self):
        phi = q(Fraction(1, 2), Fraction(1, 2))
        two = q(2)

        # The same shape ratio r has two complementary t-branches.
        for ratio in (phi, two, q(Fraction(3, 2))):
            t_low = shape_parameter_low(ratio)
            t_high = shape_parameter_high(ratio)
            self.assertEqual(add(t_low, t_high), q(1))
            self.assertEqual(stachel_cos2(t_low), shape_cos2_low(ratio))
            self.assertEqual(stachel_cos2(t_high), shape_cos2_high(ratio))

        self.assertEqual(shape_parameter_low(phi), q(Fraction(3, 2), Fraction(-1, 2)))
        self.assertEqual(shape_parameter_high(phi), q(Fraction(-1, 2), Fraction(1, 2)))
        self.assertEqual(shape_cos2_low(phi), q(Fraction(5, 8)))
        self.assertEqual(shape_cos2_high(phi), q(Fraction(7, 16), Fraction(-3, 16)))

        self.assertEqual(shape_parameter_low(two), q(Fraction(1, 3)))
        self.assertEqual(shape_parameter_high(two), q(Fraction(2, 3)))
        self.assertEqual(shape_cos2_low(two), q(Fraction(3, 4)))
        self.assertEqual(shape_cos2_high(two), q(0))


if __name__ == "__main__":
    unittest.main()
