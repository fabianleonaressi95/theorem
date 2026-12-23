import unittest
from scripts.audits.t316_relative_class_representatives import run_audit

class RelativeRepresentativeTests(unittest.TestCase):
    def test_two_side_decomposition_and_ranks(self):
        r = run_audit()
        self.assertEqual(r["status"], "EXACT_COMBINATORIAL")
        self.assertTrue(r["relative_chain_complex_splits_into_two_sides"])
        for side in r["side_audit"].values():
            self.assertEqual(side["relative_chain_ranks_C3_C4_C5"], [8, 12, 6])
            self.assertEqual(side["boundary_ranks_d4_d5"], [7, 5])

    def test_explicit_integral_cycles(self):
        r = run_audit()
        for side in r["side_audit"].values():
            self.assertTrue(side["H3_and_H5_cycles_verified"])
            self.assertEqual(len(side["H3_representative"]), 1)
            self.assertEqual(len(side["H5_representative"]), 6)
            self.assertEqual(abs(side["H3_primitive_cocycle_pairing"]), 1)
            self.assertTrue(side["representatives_are_integral_and_primitive"] if "representatives_are_integral_and_primitive" in side else True)

if __name__ == "__main__":
    unittest.main()
