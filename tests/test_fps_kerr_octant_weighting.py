import unittest
from scripts.audit_fps_kerr_octant_weighting import build_report

class FPSKerrOctantWeightingTests(unittest.TestCase):
    def test_octant_evenness_and_rank(self):
        r=build_report()
        self.assertEqual(len(r["samples"]),4)
        self.assertTrue(all(x["weighted_kernel_rank"]==2 for x in r["samples"]))
    def test_sign_counts_and_margins(self):
        for x in build_report()["samples"]:
            self.assertEqual((x["negative_entries"],x["positive_entries"],x["zero_entries"]),(16,16,32))
            self.assertEqual(x["max_abs_row_sum"],0.0)
            self.assertEqual(x["max_abs_column_sum"],0.0)
    def test_frame_dragging_decays_outward(self):
        values=[x["abs_omega"] for x in build_report()["samples"]]
        self.assertTrue(all(values[i]>values[i+1] for i in range(len(values)-1)))
    def test_nonzero_singular_value_formula(self):
        for x in build_report()["samples"]:
            self.assertAlmostEqual(x["weighted_kernel_nonzero_singular_value"],
                                   8*x["omega_over_inverse_M"]**2/3,places=14)

if __name__=="__main__":
    unittest.main()
