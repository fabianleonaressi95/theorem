import importlib.util
from pathlib import Path
import math
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_alpha_geometric_normalization.py"
SPEC = importlib.util.spec_from_file_location("audit_alpha_geometric_normalization", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestAlphaGeometricNormalizationAudit(unittest.TestCase):
    def test_exact_cube_volume_partition(self):
        report = AUDIT.cube_partition()
        self.assertAlmostEqual(report["four_corner_tetrahedra_fraction"], 2.0 / 3.0)
        self.assertAlmostEqual(report["central_regular_tetrahedron_fraction"], 1.0 / 3.0)
        self.assertAlmostEqual(report["sum"], 1.0)
        self.assertAlmostEqual(report["central_edge_over_cube_edge"], math.sqrt(2.0))

    def test_estimates_are_evaluated_separately(self):
        report = AUDIT.audit()
        values = report["estimates_alpha_inverse"]
        self.assertAlmostEqual(values["Wyler"], 137.0360824481643, places=10)
        self.assertAlmostEqual(values["Pellis_golden"], 137.0359991647656, places=10)
        self.assertAlmostEqual(values["Pellis_log"], 137.0359990781755, places=10)

    def test_codata_2022_reference_is_current_baseline(self):
        report = AUDIT.audit()
        self.assertEqual(report["reference"]["alpha_inverse"], 137.035999177)
        self.assertEqual(report["reference"]["standard_uncertainty"], 0.000000021)

    def test_naive_two_thirds_insertion_is_not_a_small_correction(self):
        report = AUDIT.audit()
        self.assertGreater(report["naive_wyler_relative_shift"], 0.10)
        self.assertLess(report["naive_wyler_relative_shift"], 0.11)

    def test_gauge_normalization_requires_charge_input(self):
        result = AUDIT.gauge_normalization(q=1.0, kinetic_coefficient=1.5)
        self.assertAlmostEqual(result["q_effective"], math.sqrt(2.0 / 3.0))
        self.assertAlmostEqual(result["alpha_effective"], 1.0 / (6.0 * math.pi))
        self.assertEqual(AUDIT.audit()["derivation_status"], "NOT_DERIVED")

    def test_invalid_kinetic_coefficient_rejected(self):
        with self.assertRaises(ValueError):
            AUDIT.gauge_normalization(q=1.0, kinetic_coefficient=0.0)


if __name__ == "__main__":
    unittest.main()
