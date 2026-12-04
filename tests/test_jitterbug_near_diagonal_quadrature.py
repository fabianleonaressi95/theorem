import unittest
import numpy as np
from audits.jitterbug_near_diagonal_quadrature import regularized_segment_pair_integral, segment_segment_distance


class TestJitterbugNearDiagonalQuadrature(unittest.TestCase):
    def test_coincident_segment_matches_closed_form(self):
        length, core = 0.01, 0.0002
        expected = 2 * (length*np.arcsinh(length/core) - (np.hypot(core,length)-core))
        value = regularized_segment_pair_integral(
            [0,0,0], [length,0,0], [0,0,0], [length,0,0], core)
        self.assertAlmostEqual(value, expected, places=14)

    def test_reversed_coincident_segment_changes_orientation_sign(self):
        value = regularized_segment_pair_integral(
            [0,0,0], [0.01,0,0], [0.01,0,0], [0,0,0], 0.0002)
        self.assertLess(value, 0)

    def test_adjacent_segments_refine_to_stable_value(self):
        a = np.array([0.,0,0])
        b = np.array([0.01,0,0])
        d = b + np.array([0.005,0.008660254037844,0])
        coarse = regularized_segment_pair_integral(
            a,b,b,d,0.0002,rtol=2e-6,max_panels=64)
        fine = regularized_segment_pair_integral(
            a,b,b,d,0.0002,rtol=2e-9,max_panels=128)
        self.assertAlmostEqual(coarse,fine,delta=2e-8*abs(fine))


    def test_segment_distance_detects_crossing_parallel_and_skew_cases(self):
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0.5,-1,0], [0.5,1,0]), 0.0, places=14)
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0,1,0], [1,1,0]), 1.0, places=14)
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0,0,2], [1,0,2]), 2.0, places=14)

    def test_segment_distance_rejects_degenerate_segments(self):
        with self.assertRaises(ValueError):
            segment_segment_distance([0,0,0], [0,0,0],
                                     [0,1,0], [1,1,0])

    def test_invalid_segments_and_core_rejected(self):
        with self.assertRaises(ValueError):
            regularized_segment_pair_integral([0,0,0],[0,0,0],[0,0,0],[1,0,0],0.1)
        with self.assertRaises(ValueError):
            regularized_segment_pair_integral([0,0,0],[1,0,0],[0,0,0],[1,0,0],0)


if __name__ == "__main__":
    unittest.main()
