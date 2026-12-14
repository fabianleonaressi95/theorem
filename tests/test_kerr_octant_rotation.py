import unittest
from scripts.audit_kerr_octant_rotation import SIGNS, build_report, kernel_entry, exact_integer_kernel

class KerrOctantRotationTests(unittest.TestCase):
    def test_eight_octants(self):
        self.assertEqual(len(SIGNS), 8)
        self.assertEqual(len(set(SIGNS)), 8)

    def test_local_rotation_components_change_sign(self):
        self.assertEqual(kernel_entry((1,1,1),(1,1,1)), 2/3)
        self.assertEqual(kernel_entry((1,-1,1),(1,-1,1)), 2/3)
        self.assertEqual(kernel_entry((1,1,1),(-1,-1,-1)), -2/3)

    def test_signed_pair_counts(self):
        report = build_report()
        self.assertEqual(report["negative_entries"], 16)
        self.assertEqual(report["positive_entries"], 16)
        self.assertEqual(report["zero_entries"], 32)

    def test_zero_row_and_column_sums(self):
        report = build_report()
        self.assertEqual(report["row_sums"], [0]*8)
        self.assertEqual(report["column_sums"], [0]*8)

    def test_mixed_sector_and_rank(self):
        report = build_report()
        self.assertEqual(report["decomposition_dimensions"],
                         {"constant":1,"row":7,"column":7,"mixed":49})
        self.assertEqual(report["rank"], 2)

    def test_spin_reversal_cross_cap(self):
        q = (1,-1,1)
        self.assertEqual(kernel_entry(q,q,1,1), 2/3)
        self.assertEqual(kernel_entry(q,q,1,-1), -2/3)

    def test_integer_kernel_is_doubly_centred(self):
        b = exact_integer_kernel()
        self.assertTrue(all(sum(row)==0 for row in b))
        self.assertTrue(all(sum(b[i][j] for i in range(8))==0 for j in range(8)))

if __name__ == "__main__":
    unittest.main()
