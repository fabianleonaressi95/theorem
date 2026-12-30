import unittest
from scripts.audits.binocular_blind_matching_benchmark import run_benchmark, one_trial

class BlindMatchingBenchmarkTests(unittest.TestCase):
    def test_deterministic_and_no_oracle_order(self):
        a=run_benchmark(seeds=8)
        b=run_benchmark(seeds=8)
        self.assertEqual(a,b)
        self.assertFalse(a["protocol"]["oracle_correspondences_or_cyclic_order_given_to_matchers"])
        self.assertEqual(a["protocol"]["right_view_order"],"randomly permuted independently on every seed")

    def test_epipolar_geometry_reduces_false_matches(self):
        r=run_benchmark(seeds=20)
        A=r["models"]["A_disparity_only"]["mean"]
        B=r["models"]["B_calibrated_epipolar"]["mean"]
        self.assertLess(B["false_matches"],A["false_matches"])
        self.assertGreater(B["precision"],A["precision"])

    def test_orientation_model_is_reported_as_surrogate(self):
        r=run_benchmark(seeds=10)
        self.assertIn("local tangent PCA",r["models"]["C_epipolar_plus_orientation"]["score"])
        self.assertEqual(r["epistemic_status"]["original_citti_sarti_kernel"],"NOT IMPLEMENTED; C is a local tangent-association surrogate")

    def test_parameter_validation(self):
        with self.assertRaises(ValueError):
            run_benchmark(seeds=0)

if __name__=="__main__": unittest.main()
