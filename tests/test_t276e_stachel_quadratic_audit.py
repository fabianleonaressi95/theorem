import unittest
from fractions import Fraction

from audits.t276e_stachel_quadratic_audit import (
    quadratic_response, first_forward_difference, second_forward_difference,
    continuous_derivative, stachel_shape_ratio,
    jessen_vertex_similarity_certificate, jessen_vertex_orientation_certificate,
    stachel_tau_landmark, stachel_a13_landmark,
    coxeter_stott_ratio_from_stachel_t, coxeter_stott_oriented_ratio_from_stachel_t,
    exact_summary,
)


class StachelQuadraticAuditTests(unittest.TestCase):
    def test_quadratic_values(self):
        self.assertEqual(quadratic_response(0), Fraction(1, 2))
        self.assertEqual(quadratic_response(4), Fraction(3, 5))
        self.assertEqual(quadratic_response(6), Fraction(7, 10))
        self.assertEqual(quadratic_response(7), Fraction(61, 80))

    def test_forward_differences_are_not_derivatives(self):
        self.assertEqual(first_forward_difference(0), Fraction(1, 80))
        self.assertEqual(first_forward_difference(3), Fraction(3, 80))
        self.assertEqual(second_forward_difference(), Fraction(1, 120))
        self.assertEqual(continuous_derivative(0), Fraction(1, 120))

    def test_stachel_parameter_shape_ratios(self):
        self.assertEqual(stachel_shape_ratio(Fraction(1, 2)), 1)
        self.assertEqual(stachel_shape_ratio(Fraction(1, 3)), 2)
        self.assertEqual(stachel_shape_ratio(Fraction(2, 3)), 2)
        # Exact algebraic data: cos(tau)^2 at t=1/Phi is
        # (7 - 3*sqrt(5))/16; at t=1/Phi^2, cos(tau)=sqrt(10)/4.
        summary = exact_summary()
        self.assertEqual(
            summary["cos_tau_squared_at_1_over_phi"],
            (Fraction(7, 16), Fraction(-3, 16)),
        )
        self.assertEqual(summary["cos_tau_at_1_over_phi_squared"], "sqrt(10)/4")
        self.assertEqual(summary["panel_dihedral_cosine"], Fraction(-1, 3))

    def test_jessen_vertex_set_and_orientation(self):
        self.assertTrue(jessen_vertex_similarity_certificate(Fraction(1, 3)))
        self.assertTrue(jessen_vertex_similarity_certificate(Fraction(2, 3)))
        self.assertEqual(jessen_vertex_orientation_certificate(Fraction(1, 3)), "direct")
        self.assertEqual(jessen_vertex_orientation_certificate(Fraction(2, 3)), "reflected")

    def test_exact_stachel_tau_and_a13_landmarks(self):
        self.assertEqual(stachel_tau_landmark(Fraction(1, 3)),
                         ("1/2", "sqrt(3)/2", "pi/6"))
        self.assertEqual(stachel_tau_landmark(Fraction(2, 3)),
                         ("1", "0", "pi/2"))
        self.assertEqual(stachel_a13_landmark(Fraction(1, 3)),
                         (("sqrt(3)/3", "2/3", "sqrt(2)/3"), Fraction(1)))
        self.assertEqual(stachel_a13_landmark(Fraction(2, 3)),
                         (("0", "-1/3", "2*sqrt(2)/3"), Fraction(1)))

    def test_stachel_to_coxeter_stott_parameter(self):
        self.assertEqual(coxeter_stott_ratio_from_stachel_t(Fraction(1, 3)), 2)
        self.assertEqual(coxeter_stott_ratio_from_stachel_t(Fraction(2, 3)), 2)
        self.assertEqual(coxeter_stott_oriented_ratio_from_stachel_t(Fraction(1, 3)),
                         Fraction(1, 2))
        self.assertEqual(coxeter_stott_oriented_ratio_from_stachel_t(Fraction(2, 3)),
                         Fraction(2))

    def test_epistemic_boundaries_remain_explicit(self):
        summary = exact_summary()
        self.assertEqual(summary["full_jessen_mechanism_identity"], "OPEN")
        self.assertEqual(summary["quadratic_geometric_origin"], "CONDITIONAL")


if __name__ == "__main__":
    unittest.main()
