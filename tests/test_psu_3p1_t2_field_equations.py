import unittest
import sympy as sp

from scripts.audit_psu_3p1_t2_field_equations import audit, build_einstein_tensor, field_equations, audit_geometry_identities


class PSU3P1T2FieldEquationTests(unittest.TestCase):
    def test_exact_einstein_tensor_components(self):
        result = audit()
        self.assertEqual(result["einstein_components_verified"], 4)
        self.assertIn("G_munu=kappa*T_munu", result["field_equation_convention"])

    def test_global_negative_density_is_exact_and_lapse_independent(self):
        result = audit_geometry_identities()
        self.assertTrue(result["density_identity_exact"])
        self.assertTrue(result["kappa_rho_strictly_negative"])
        self.assertTrue(result["kappa_rho_lapse_independent"])
        self.assertEqual(
            result["kappa_rho"],
            "-r0**2/r(l)**4 - 1/(r(l)*(R+r(l)))",
        )

    def test_radial_nec_factorization_and_threshold(self):
        result = audit_geometry_identities()
        self.assertTrue(result["nec_factorization_exact"])
        self.assertIn("reverse inequality for l<0", result["radial_nec_threshold"])
        self.assertIn("punctured neighborhood", result["smooth_even_lapse"])

    def test_throat_negative_energy_and_radial_nec(self):
        result = audit()
        self.assertEqual(result["throat_radial_pressure"], "0")
        self.assertIn("strictly violated", result["radial_NEC"])
        self.assertIn("R+2*r0", result["throat_rho"])

    def test_lapse_not_fixed_without_matter_closure(self):
        self.assertIn("not uniquely determined", audit()["lapse_status"])

    def test_radial_lapse_equation_and_throat_degeneracy(self):
        result = field_equations()
        l = sp.Symbol("l", real=True)
        a, b = sp.Function("a")(l), sp.Function("b")(l)
        kappa = sp.Symbol("kappa", positive=True)
        p_l = sp.Symbol("p_l")
        expected = (kappa*p_l-a*b)/(a+b)
        self.assertEqual(sp.simplify(result["radial_lapse_rate"]-expected), 0)
        self.assertEqual(result["throat_components"][1], 0)

    def test_builder_returns_four_orthonormal_components(self):
        self.assertEqual(len(build_einstein_tensor()[-1]), 4)


if __name__ == "__main__":
    unittest.main()
