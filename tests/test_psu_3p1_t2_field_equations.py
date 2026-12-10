import unittest
import sympy as sp

from scripts.audit_psu_3p1_t2_field_equations import audit, build_einstein_tensor, field_equations


class PSU3P1T2FieldEquationTests(unittest.TestCase):
    def test_exact_einstein_tensor_components(self):
        result = audit()
        self.assertEqual(result["einstein_components_verified"], 4)
        self.assertIn("G_munu=kappa*T_munu", result["field_equation_convention"])

    def test_throat_negative_energy_and_radial_nec(self):
        result = audit()
        self.assertEqual(result["throat_radial_pressure"], "0")
        self.assertIn("strictly violated", result["radial_NEC"])
        self.assertIn("R+2*r0", result["throat_rho"])

    def test_lapse_not_fixed_without_matter_closure(self):
        self.assertIn("not uniquely determined", audit()["lapse_status"])

    def test_radial_lapse_equation_and_throat_degeneracy(self):
        result = field_equations()
        self.assertEqual(len(result["equations"]), 4)
        self.assertEqual(result["throat_components"][1], 0)
        self.assertEqual(
            sp.simplify(result["radial_lapse_rate"] -
                        (sp.Symbol("kappa")*sp.Symbol("p_l")
                         - sp.Function("a")(sp.Symbol("l", real=True))
                           * sp.Function("b")(sp.Symbol("l", real=True)))
                        / (sp.Function("a")(sp.Symbol("l", real=True))
                           + sp.Function("b")(sp.Symbol("l", real=True)))),
            0,
        )

    def test_builder_returns_four_orthonormal_components(self):
        self.assertEqual(len(build_einstein_tensor()[-1]), 4)


if __name__ == "__main__":
    unittest.main()
