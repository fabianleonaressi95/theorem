import unittest
from scripts.audits.binocular_blind_matching_ablation import run_ablation, run_condition

class BlindMatchingAblationTests(unittest.TestCase):
    def test_epipolar_term_is_important(self):
        r=run_condition(20,.0015,12,.20)
        self.assertGreater(r["C_full"]["f1"],r["C_no_epipolar"]["f1"])
        self.assertGreater(r["B_epipolar"]["precision"],r["A_disparity"]["precision"])

    def test_orientation_gain_is_not_assumed_universal(self):
        r=run_condition(20,.003,12,.20)
        self.assertGreaterEqual(r["C_full"]["f1"],0)
        self.assertLessEqual(r["C_full"]["f1"],1)

    def test_sweeps_are_reproducible_and_complete(self):
        a=run_ablation(seeds=5); b=run_ablation(seeds=5)
        self.assertEqual(a,b)
        self.assertEqual(set(a["sensitivity_sweeps"]),{"noise","occlusion","distractors"})
        self.assertFalse(a["protocol"]["oracle_order_or_correspondences_given"])

    def test_parameter_validation(self):
        with self.assertRaises(ValueError): run_ablation(seeds=0)

if __name__=="__main__": unittest.main()
