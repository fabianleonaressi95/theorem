import importlib.util
from pathlib import Path
import math
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_alpha_mo_mt_identifiability.py"
SPEC = importlib.util.spec_from_file_location("audit_alpha_mo_mt_identifiability", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestAlphaMoMtIdentifiability(unittest.TestCase):
    def test_field_rescaling_preserves_physical_alpha(self):
        result = AUDIT.rescale_gauge_field(q=0.37, C=1.25, scale=2.4)
        self.assertTrue(math.isclose(result["alpha_before"], result["alpha_after"], rel_tol=1e-14))

    def test_fixed_kinematics_allows_distinct_alpha_values(self):
        result = AUDIT.same_kinematics_different_alpha(C=1.0)
        self.assertTrue(result["mechanical_input_held_fixed"])
        self.assertTrue(result["non_identifiable"])
        self.assertEqual(len(set(result["alpha_values"])), 3)

    def test_mo_has_no_gauge_action_or_representation(self):
        status = AUDIT.BRANCH_STATUS["M_O"]
        self.assertFalse(status["gauge_connection"])
        self.assertFalse(status["matter_representation"])
        self.assertFalse(status["maxwell_action"])

    def test_mt_remains_source_level_only(self):
        status = AUDIT.BRANCH_STATUS["M_T"]
        self.assertIn("no panel Jacobian", status["kinematic_data"])
        self.assertFalse(status["maxwell_action"])

    def test_invalid_normalization_rejected(self):
        with self.assertRaises(ValueError):
            AUDIT.alpha_from_maxwell(1.0, 0.0)
        with self.assertRaises(ValueError):
            AUDIT.rescale_gauge_field(1.0, 1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
