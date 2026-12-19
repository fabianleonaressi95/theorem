"""Regression tests for the exact Q6 H1 fixed-vertex certificate."""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "audit_q6_h1_orbifold_v6.py"
SPEC = importlib.util.spec_from_file_location("audit_q6_h1_orbifold_v6", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestQ6H1OrbifoldV6(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = AUDIT.compute_certificate()

    def test_group_and_conjugacy_partition_are_exact(self):
        group = self.certificate["group"]
        self.assertEqual(group["order"], 4608)
        self.assertTrue(group["faithful_action_on_64_vertices"])
        self.assertEqual(group["conjugacy_class_count"], 65)
        self.assertEqual(group["class_sizes_sum"], 4608)
        self.assertEqual(group["generating_set_size"], 11)
        self.assertEqual(group["representative_invariance_checks"], 4608)

    def test_v6_is_rational_irreducible_with_exact_character(self):
        v6 = self.certificate["v6"]
        self.assertEqual(v6["field"], "Q")
        self.assertEqual(v6["dimension"], 6)
        self.assertTrue(v6["explicit_integral_6x6_matrices"])
        self.assertTrue(v6["representation_law_checked_on_all_elements_and_generators"])
        self.assertEqual(v6["character_norm_numerator"], 4608)
        self.assertEqual(v6["character_norm_denominator"], 4608)
        self.assertEqual(v6["frobenius_schur_numerator"], 4608)
        self.assertEqual(v6["frobenius_schur_denominator"], 4608)
        self.assertTrue(v6["irreducible"])
        self.assertEqual(v6["frobenius_schur_indicator"], 1)
        self.assertEqual(v6["character_first_10"], [6, 0, -4, 0, -4, 0, 2, 0, -4, 0])
        self.assertEqual(v6["exact_multiplicity_in_T201_mixed_V11"], 1)
        self.assertEqual(v6["V11_exact_7d_factor_decomposition"],
                         "Q^8 / Q = A(1'x-) + B(3x+) + C(3'x-)")
        self.assertTrue(v6["T201_sign6_twist_is_exact_character"])
        self.assertEqual(v6["T201_sign6_restriction_to_G0"],
                         "sign4(low) * sign4(high)")
        self.assertEqual(v6["T201_twisted_G0_pair"],
                         "(1x- tensor 3'x+) + (3'x+ tensor 1x-)")

    def test_nine_fixed_vertex_sectors_and_exact_multiplicities(self):
        sectors = self.certificate["fixed_vertex_sectors"]
        rows = sectors["sectors_sorted_by_class_size"]
        self.assertEqual(sectors["classes_with_nonempty_fixed_set"], 9)
        self.assertEqual(sectors["classes_with_empty_fixed_set"], 56)
        self.assertTrue(all(r["centralizer_invariant_dimension"] == 1 for r in rows))
        expected = [
            (1, 1, 4608, 64, 6, 1),
            (12, 2, 384, 32, 4, 3),
            (16, 3, 288, 16, 3, 2),
            (36, 2, 128, 16, 2, 2),
            (48, 2, 96, 8, 0, 1),
            (64, 3, 72, 4, 0, 1),
            (96, 6, 48, 8, 1, 3),
            (288, 4, 16, 4, 0, 2),
            (384, 6, 12, 2, 0, 1),
        ]
        observed = [
            (r["class_size"], r["element_order"], r["centralizer_order"],
             r["fixed_vertices"], r["chi_v6_representative"],
             r["induced_v6_multiplicity"])
            for r in rows
        ]
        self.assertEqual(observed, expected)
        self.assertEqual(sectors["twisted_nonidentity_v6_multiplicity"], 15)
        self.assertEqual(
            sectors["total_inertia_v6_multiplicity_in_this_permutation_model"], 16
        )

    def test_scope_is_not_mislabeled_as_cohomology(self):
        warning = self.certificate["scope_warning"]
        self.assertIn("Not H*(T^6)", warning)
        self.assertIn("Borel equivariant", warning)
        self.assertIn("not", warning.lower())


if __name__ == "__main__":
    unittest.main()
