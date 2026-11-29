import unittest

from scripts.audit_q6_q6_4skeleton_homology_t170 import audit


class Q6FourSkeletonHomologyT170Tests(unittest.TestCase):
    def test_exact_cubical_homology(self):
        report = audit()
        self.assertEqual(report["cell_counts_C0_to_C4"], [64, 192, 240, 160, 60])
        self.assertEqual(
            report["boundary_ranks_d1_to_d5"],
            {"1": 63, "2": 129, "3": 111, "4": 49, "5": 11},
        )
        self.assertEqual(report["betti_numbers_H0_to_H4"], [1, 0, 0, 0, 11])
        self.assertEqual(report["euler_characteristic"], 12)

    def test_no_homotopy_equivalent_connected_4_manifold(self):
        report = audit()
        self.assertEqual(report["H4_rank"], 11)
        self.assertEqual(report["connected_compact_4_manifold_top_homology_rank_bound"], 1)
        self.assertFalse(report["homotopy_equivalent_connected_4_manifold_possible"])


if __name__ == "__main__":
    unittest.main()
