import unittest
import numpy as np
from audits.jitterbug_near_diagonal_quadrature import (\n    regularized_segment_pair_integral, segment_segment_distance,\n    duffy_regularized_segment_pair_integral,\n)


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


    def test_duffy_near_crossing_is_reciprocal_and_orientation_aware(self):
        angle = np.deg2rad(30.0)
        p0, p1 = np.array([-0.5, 0.0, 0.0]), np.array([0.5, 0.0, 0.0])
        direction = np.array([np.cos(angle), np.sin(angle), 0.0])
        q0, q1 = -0.5 * direction, 0.5 * direction
        core = 0.02
        value = duffy_regularized_segment_pair_integral(
            p0, p1, q0, q1, core)
        reciprocal = duffy_regularized_segment_pair_integral(
            q0, q1, p0, p1, core)
        reversed_orientation = duffy_regularized_segment_pair_integral(
            p0, p1, q1, q0, core)
        self.assertTrue(np.isfinite(value))
        self.assertNotEqual(value, 0.0)
        self.assertAlmostEqual(value, reciprocal, delta=2e-6 * abs(value))
        self.assertAlmostEqual(value, -reversed_orientation,
                               delta=2e-6 * abs(value))

    def test_duffy_rejects_parallel_and_boundary_minima(self):
        with self.assertRaises(ValueError):
            duffy_regularized_segment_pair_integral(
                [0,0,0], [1,0,0], [0,0.01,0], [1,0.01,0], 0.001)
        with self.assertRaises(ValueError):
            duffy_regularized_segment_pair_integral(
                [0,0,0], [1,0,0], [1,0.01,0], [1,1,0], 0.001)

    def test_segment_distance_detects_crossing_parallel_and_skew_cases(self):
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0.5,-1,0], [0.5,1,0]), 0.0, places=14)
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0,1,0], [1,1,0]), 1.0, places=14)
        self.assertAlmostEqual(segment_segment_distance(
            [0,0,0], [1,0,0], [0,0,2], [1,0,2]), 2.0, places=14)

    def test_segment_distance_is_scale_invariant(self):
        base = segment_segment_distance(
            [0,0,0], [1,0,0], [0.5,-1,0.25], [0.5,1,0.25])
        for scale in (1e-8, 1e-4, 1.0, 1e2):
            scaled = segment_segment_distance(
                np.array([0,0,0]) * scale,
                np.array([1,0,0]) * scale,
                np.array([0.5,-1,0.25]) * scale,
                np.array([0.5,1,0.25]) * scale)
            self.assertAlmostEqual(scaled / scale, base, places=12)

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
