import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t334_hesse_geometric_vanishing_cycle_marking.py"
SPEC = importlib.util.spec_from_file_location("t334_hesse_geometric_vanishing_cycle_marking", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT334HesseGeometricVanishingCycleMarking(unittest.TestCase):
    def test_source_slopes_are_primitive_and_distinct_mod_three(self):
        result = MODULE.audit()
        self.assertTrue(result["primitive_slopes"])
        self.assertTrue(result["four_distinct_P1_F3_classes"])

    def test_each_local_monodromy_is_gamma_three_parabolic(self):
        result = MODULE.audit()
        self.assertTrue(result["all_local_checks"])
        self.assertEqual(result["local_monodromies"], [
            [[1, 0], [-3, 1]],
            [[1, 3], [0, 1]],
            [[-2, 3], [-3, 4]],
            [[4, 3], [-3, -2]],
        ])

    def test_geometric_slope_order_has_exact_identity_product(self):
        result = MODULE.audit()
        self.assertEqual(result["ordered_labels"], [1, 3, 2, 4])
        self.assertEqual(result["ordered_product"], [[1, 0], [0, 1]])
        self.assertTrue(result["product_is_identity"])


if __name__ == "__main__":
    unittest.main()
