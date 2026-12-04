import unittest
import numpy as np
from scripts.audit_vesica_jitterbug_case3_static_local_isolation import audit, pack_candidate, analytic_jacobian, finite_difference_jacobian, graph_normals_and_derivatives, PANELS, NAMES, NORMAL_NODE, PANEL_LABELS
from scripts.audit_vesica_jitterbug_case3_static_minor_interval import certify

class Case3StaticLocalIsolationTests(unittest.TestCase):
    def test_augmented_analytic_jacobian_matches_finite_difference(self):
        z = pack_candidate()
        J = analytic_jacobian(z)
        Jfd = finite_difference_jacobian(z, step=1e-6)
        self.assertEqual(J.shape, (48, 46))
        self.assertLess(np.linalg.norm(J-Jfd)/max(1.0, np.linalg.norm(Jfd)), 1e-8)

    def test_central_candidate_and_translation_gauge(self):
        report = audit()
        self.assertEqual(report['status'], 'PASS')
        self.assertLess(report['residual_l2'], 1e-12)
        self.assertEqual(report['raw_jacobian']['rank_at_1e-10_relative'], 43)
        self.assertEqual(report['raw_jacobian']['nullity'], 3)
        self.assertEqual(set(report['translation_gauge_fixed_jacobian']['rank_by_relative_threshold'].values()), {43})
        self.assertGreater(report['translation_gauge_fixed_jacobian']['smallest_singular_value'], 1e-3)

    def test_translation_modes_are_exact_kernel_modes(self):
        J = analytic_jacobian(pack_candidate())
        modes = np.zeros((46, 3))
        for axis in range(3):
            modes[axis:36:3, axis] = 1.0
        normals, _, _ = graph_normals_and_derivatives(2*np.pi/3, 2*np.pi/3)
        for pi, panel in enumerate(PANELS):
            ni = NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])
            modes[36+pi, :] = normals[ni]
        self.assertLess(np.linalg.norm(J @ modes), 1e-12)

    def test_interval_minor_determinant_excludes_zero(self):
        report = certify(dps=60)
        self.assertEqual(report['status'], 'CERTIFIED')
        self.assertEqual(report['minor_shape'], [43, 43])
        self.assertEqual(report['interval_pivots_excluding_zero'], 43)
        # The reported determinant enclosure itself must lie strictly on one
        # side of zero; checking pivot count alone is not a certificate.
        import mpmath as mp
        lower = mp.iv.mpf(report['determinant_interval_lower'])
        upper = mp.iv.mpf(report['determinant_interval_upper'])
        self.assertNotIn(0, lower)
        self.assertNotIn(0, upper)
        self.assertEqual(lower.a > 0, upper.a > 0)

if __name__ == '__main__':
    unittest.main()
