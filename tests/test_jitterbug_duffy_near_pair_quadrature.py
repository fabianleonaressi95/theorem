import unittest
import numpy as np

from audits.jitterbug_duffy_near_pair_quadrature import (
    NearParallelPairError, duffy_regularized_segment_pair_integral,
)


class TestJitterbugDuffyNearPairQuadrature(unittest.TestCase):
    def test_nonparallel_near_intersection_matches_refined_reference(self):
        p0, p1 = [0, 0, 0], [1, 0, 0]
        q0 = [0.5, -0.5, 1e-4]
        q1 = [0.5 + 0.5*np.cos(0.15), -0.5 + 0.5*np.sin(0.15), 1e-4]
        value = duffy_regularized_segment_pair_integral(
            p0, p1, q0, q1, 2e-4)
        self.assertAlmostEqual(value, 0.863117388, delta=2e-8)

    def test_reciprocity_and_orientation(self):
        p0, p1 = [0, 0, 0], [1, 0, 0]
        q0 = [0.5, -0.5, 1e-4]
        q1 = [0.5 + 0.5*np.cos(0.15), -0.5 + 0.5*np.sin(0.15), 1e-4]
        pq = duffy_regularized_segment_pair_integral(p0, p1, q0, q1, 2e-4)
        qp = duffy_regularized_segment_pair_integral(q0, q1, p0, p1, 2e-4)
        reverse = duffy_regularized_segment_pair_integral(p1, p0, q0, q1, 2e-4)
        self.assertAlmostEqual(pq, qp, delta=2e-8*abs(pq))
        self.assertAlmostEqual(pq, -reverse, delta=2e-8*abs(pq))

    def test_boundary_closest_point_converges_within_extended_ladder(self):
        # Regression for the CI failure on the nine-loop mutual audit: the
        # closest parameters sit on a segment endpoint, which slows the
        # Duffy convergence enough to need orders above 32.
        value = duffy_regularized_segment_pair_integral(
            [0.07059521, 0.07059521, 0.00011547],
            [0.07059521, 0.04702498, -0.02345476],
            [0.07082615, 0.07082615, 0.00011547],
            [0.04725592, 0.07082615, 0.0236857],
            2e-4,
        )
        self.assertAlmostEqual(value, -0.025372849816346, delta=1e-9)

    def test_sub_core_distance_pair_needs_order_above_96(self):
        # Second CI failure: centreline distance 1e-4 m is below the 2e-4 m
        # core radius, so the near field is flatter and wider; convergence
        # only appears beyond order 96.
        value = duffy_regularized_segment_pair_integral(
            [0.07059521, 0.07059521, 0.00011547],
            [0.07059521, 0.04702498, -0.02345476],
            [0.0706529431, 0.0706529431, -0.0000577350269],
            [0.04708272, 0.07065294, 0.02351249],
            2e-4,
        )
        self.assertAlmostEqual(value, -0.025864527690439, delta=1e-9)

    def test_near_parallel_pair_is_rejected_explicitly(self):
        with self.assertRaises(NearParallelPairError):
            duffy_regularized_segment_pair_integral(
                [0, 0, 0], [1, 0, 0],
                [0, 1e-4, 0], [1, 1e-4, 0], 2e-4)


if __name__ == "__main__":
    unittest.main()
