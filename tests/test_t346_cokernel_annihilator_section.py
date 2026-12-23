import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import t346_cokernel_annihilator_section as t346


class T346CokernelAnnihilatorSectionTests(unittest.TestCase):
    def test_exact_section_avoids_prime_eleven(self):
        result = t346.audit()
        self.assertEqual(result["integer_lift_identity"], "P*X = D*I_9 (exact)")
        self.assertEqual(result["right_inverse_identity"], "P*R = I_9 (exact)")
        self.assertEqual(result["cokernel_order_11_valuation"], 0)
        self.assertEqual(result["section_denominator_11_valuation"], 0)
        self.assertEqual(result["overlattice_index_11_valuation"], 0)
        self.assertTrue(result["11_eliminated_from_this_exact_section"])
        self.assertEqual(result["section_canonicality"], "NONCANONICAL")


if __name__ == "__main__":
    unittest.main()
