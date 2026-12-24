import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t326_hesse_monodromy import audit


class T326HesseMonodromyTests(unittest.TestCase):
    def test_four_projective_singular_fibers(self):
        data = audit()
        self.assertEqual(data["singular_parameter_count"], 4)
        self.assertEqual(data["discriminant_multiplicity_each"], 3)
        self.assertTrue(data["j_pole_divisor_matches_discriminant"])
        self.assertEqual(data["fiber_configuration_after_resolving_base_points"], "I3 + I3 + I3 + I3")

    def test_local_monodromy_class(self):
        data = audit()
        self.assertEqual(data["local_monodromy_conjugacy_class"], "conjugate in SL(2,Z) to [[1,3],[0,1]]")
        self.assertEqual(data["explicit_common_basis_matrices"], "NOT COMPUTED")

    def test_flat_comparison_is_not_overclaimed(self):
        self.assertEqual(audit()["gauss_manin_identification_with_fixed_artinian_line"], "OPEN")


if __name__ == "__main__":
    unittest.main()
