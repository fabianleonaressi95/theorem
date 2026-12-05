import unittest

import numpy as np

from audits.jitterbug_nine_loop_mutual_inductance import (
    subdivided_polygon, triangle_winding, regularized_neumann,
    stacked_loop_pack, _stack_self_integral,
    build_inductance_matrix, build_nine_loop_run, receiver_triangles_at_frames,
)


class TestJitterbugNineLoopMutualInductance(unittest.TestCase):
    def test_polygon_subdivision_closes_and_preserves_length(self):
        tri = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        points, dl = subdivided_polygon(tri, 4)
        self.assertEqual(points.shape, (12, 3))
        self.assertLess(np.linalg.norm(dl.sum(axis=0)), 1e-14)
        self.assertAlmostEqual(float(np.linalg.norm(dl, axis=1).sum()),
                               2.0 + np.sqrt(2.0), places=13)

    def test_stacked_loop_pack_has_declared_separation_and_preserves_turn_length(self):
        tri = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        loop = triangle_winding(tri, 4)
        packed = stacked_loop_pack(loop, 3, 0.002, np.array([0., 0., 2.]))
        points, segments = packed
        n = len(loop[0])
        self.assertEqual(points.shape, (3, n, 3))
        self.assertAlmostEqual(float(np.linalg.norm(segments, axis=2).sum()),
                               3 * (2.0 + np.sqrt(2.0)), places=12)
        centres = points.mean(axis=1)
        self.assertAlmostEqual(float(np.linalg.norm(centres[1] - centres[0])),
                               0.002, places=12)
        self.assertAlmostEqual(float(np.linalg.norm(centres[2] - centres[1])),
                               0.002, places=12)

    def test_optimized_stack_self_term_matches_explicit_turn_pair_sum(self):
        tri = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        loop = triangle_winding(tri, 5)
        pack = stacked_loop_pack(loop, 4, 0.003, np.array([0., 0., 1.]))
        explicit = regularized_neumann(pack, pack, 1, 1, 0.01)
        optimized = _stack_self_integral(pack, 0.01)
        self.assertAlmostEqual(optimized, explicit, places=12)

        coincident = stacked_loop_pack(loop, 4, 0.0, np.array([0., 0., 1.]))
        coincident_sum = regularized_neumann(coincident, coincident, 1, 1, 0.01)
        single = regularized_neumann(loop, loop, 1, 1, 0.01)
        self.assertAlmostEqual(coincident_sum, 16.0 * single, places=12)

    def test_adaptive_self_quadrature_replaces_diagonal_and_cyclic_neighbours(self):
        tri = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        loop = triangle_winding(tri, 3)
        baseline = _stack_self_integral(
            stacked_loop_pack(loop, 1, 0.0, np.array([0., 0., 1.])), 0.01)
        corrected = _stack_self_integral(
            stacked_loop_pack(loop, 1, 0.0, np.array([0., 0., 1.])), 0.01,
            accurate_self_quadrature=True)
        self.assertTrue(np.isfinite(corrected))
        self.assertGreater(corrected, 0.0)
        self.assertNotAlmostEqual(corrected, baseline, places=10)


    def test_geometric_near_mutual_quadrature_changes_only_mutual_block(self):
        tri = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        a = triangle_winding(tri, 3)
        b = triangle_winding(tri + np.array([0., 0., 0.02]), 3)
        baseline = build_inductance_matrix([a, b], [1, 1], 0.001)
        corrected = build_inductance_matrix(
            [a, b], [1, 1], 0.001,
            accurate_near_mutual_quadrature=True)
        self.assertAlmostEqual(baseline[0, 0], corrected[0, 0], places=14)
        self.assertAlmostEqual(baseline[1, 1], corrected[1, 1], places=14)
        self.assertNotAlmostEqual(baseline[0, 1], corrected[0, 1], places=12)
        self.assertAlmostEqual(corrected[0, 1], corrected[1, 0], places=14)

    def test_neumann_reciprocity_and_common_kernel_matrix(self):
        a = triangle_winding(np.array([[0., 0., 0.], [1., 0., 0.],
                                       [0., 1., 0.]]), 6)
        b = triangle_winding(np.array([[0., 0., 1.], [1., 0., 1.],
                                       [0., 1., 1.]]), 6)
        mab = regularized_neumann(a, b, 3, 5, 0.02)
        mba = regularized_neumann(b, a, 5, 3, 0.02)
        self.assertAlmostEqual(mab, mba, places=13)
        L = build_inductance_matrix([a, b], [3, 5], 0.02)
        self.assertLess(np.max(np.abs(L - L.T)), 1e-14)
        self.assertGreater(np.linalg.eigvalsh(L).min(), -1e-12)

    def test_coupled_nine_loop_run_and_energy_identity(self):
        report = build_nine_loop_run(
            ds=0.24, source_segments=64, subdivisions_per_triangle_edge=3,
            core_radius_m=0.005, source_turns=20, receiver_turns=5,
            source_voltage_peak_V=3.0, source_frequency_hz=1.0)
        self.assertEqual(report["matrix"]["dimension"], 9)
        self.assertEqual(report["geometry"]["receiver_loops"], 8)
        self.assertLess(report["matrix"]["max_reciprocity_residual_H"], 1e-14)
        self.assertGreater(report["matrix"]["minimum_eigenvalue_H"], -1e-10)
        self.assertLess(report["energy"]["relative_balance_residual"], 1e-10)
        self.assertGreater(report["currents"]["max_abs_primary_current_A"], 0.0)


    def test_receiver_geometry_uses_collapse_safe_continuation(self):
        lengths = []
        for ds in (0.06, 0.03, 0.015):
            _, _, _, arc = receiver_triangles_at_frames(ds=ds)
            lengths.append(float(arc[-1]))
        relative = abs(lengths[0] - lengths[-1]) / lengths[-1]
        self.assertLess(relative, 5e-3, msg=f"safe receiver path lengths: {lengths}")


if __name__ == "__main__":
    unittest.main()
