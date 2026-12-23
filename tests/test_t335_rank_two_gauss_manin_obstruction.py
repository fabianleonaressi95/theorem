import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t335_rank_two_gauss_manin_obstruction.py"
SPEC = importlib.util.spec_from_file_location("t335_rank_two_gauss_manin_obstruction", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT335RankTwoGaussManinObstruction(unittest.TestCase):
    def test_local_monodromies_are_integral_unipotents(self):
        result = MODULE.audit()
        self.assertEqual(result["determinants"], [1, 1])
        self.assertEqual(result["M1"], ((1, 0), (-3, 1)))
        self.assertEqual(result["M2"], ((1, 3), (0, 1)))

    def test_no_common_invariant_covector_or_vector(self):
        result = MODULE.audit()
        self.assertFalse(result["common_nonzero_invariant_covector"])
        self.assertFalse(result["common_nonzero_invariant_vector"])

    def test_no_rank_one_equivariant_quotient(self):
        result = MODULE.audit()
        self.assertTrue(result["commutator_nontrivial"])
        self.assertFalse(result["one_dimensional_equivariant_quotient_exists"])


if __name__ == "__main__":
    unittest.main()
