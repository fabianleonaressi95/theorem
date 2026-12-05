import unittest
import numpy as np
from audits.jitterbug_near_diagonal_quadrature import (
    regularized_segment_pair_integral, segment_segment_distance,
    duffy_regularized_segment_pair_integral,
)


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

    def test_duffy_boundary_closest_point_falls_back_explicitly(self):
        # Regression for the nine-loop mutual audit: this pair's closest
        # parameters sit on a segment endpoint (s=0), so the point map is
        # rejected and the caller uses the documented midpoint fallback.
        with self.assertRaises(ValueError):
            duffy_regularized_segment_pair_integral(
                [0.07059521, 0.07059521, 0.00011547],
                [0.07059521, 0.04702498, -0.02345476],
                [0.07082615, 0.07082615, 0.00011547],
                [0.04725592, 0.07082615, 0.0236857],
                2e-4,
            )

    def test_duffy_sub_core_distance_converges(self):
        # Regression for the nine-loop mutual audit: centreline distance
        # 1e-4 m is below the 2e-4 m core radius; the near field is flat and
        # wide, needing orders beyond 32 to converge.
        value = duffy_regularized_segment_pair_integral(
            [0.07059521, 0.07059521, 0.00011547],
            [0.07059521, 0.04702498, -0.02345476],
            [0.0706529431, 0.0706529431, -0.0000577350269],
            [0.04708272, 0.07065294, 0.02351249],
            2e-4, rtol=1e-9, atol=1e-14,
        )
        self.assertAlmostEqual(value, -0.025864527690439, delta=1e-9)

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
