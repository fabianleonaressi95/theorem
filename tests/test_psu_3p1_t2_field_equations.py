import unittest

import sympy as sp

from scripts.audit_psu_3p1_t2_field_equations import (
    audit,
    build_einstein_tensor,
)


class PSU3P1T2FieldEquationTests(unittest.TestCase):
    def test_exact_einstein_tensor_components(self):
        result = audit()
        self.assertEqual(result["einstein_components_verified"], 4)
        self.assertEqual(
            result["field_equation_convention"],
            "TEGR equivalent to G_munu=8*pi*G_N*T_munu",
        )

    def test_throat_requires_radial_null_energy_violation(self):
        result = audit()
        self.assertEqual(result["throat_radial_pressure"], "0")
        self.assertIn("strictly violated", result["radial_NEC"])
        self.assertIn("1/(r0**2)", result["throat_rho"])

    def test_lapse_not_fixed_without_matter_closure(self):
        result = audit()
        self.assertIn("not uniquely determined", result["lapse_status"])

    def test_builder_returns_full_diagonal_tensor(self):
        *_, einstein = build_einstein_tensor()
        self.assertEqual(
            {key for key, value in einstein.items() if value != 0},
            {(0, 0), (1, 1), (2, 2), (3, 3)},
        )


if __name__ == "__main__":
    unittest.main()
