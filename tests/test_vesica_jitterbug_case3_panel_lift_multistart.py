"""Regression tests for the deterministic Case-3 multistart panel-lift scan."""
import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_case3_lift_jacobian import (
    THETA, exact_candidate_points,
)
from scripts.audit_vesica_jitterbug_case3_panel_lift_multistart import (
    _problem, scan,
)


class Case3MultistartTests(unittest.TestCase):
    def test_exact_candidate_satisfies_all_48_equations(self):
        residual, pack, edges, incident, angle_residual = _problem(THETA, THETA)
        z = pack(exact_candidate_points())
        self.assertEqual(residual(z).shape, (48,))
        self.assertLess(float(np.linalg.norm(residual(z))), 1e-12)
        self.assertEqual(len(edges), 12)
        self.assertEqual(len(incident), 8)
        self.assertLess(angle_residual, 1e-12)

    def test_scan_is_reproducible_and_epistemically_bounded(self):
        a = scan(offsets=(0.0,), seeds=2, random_seed=123, max_iter=8)
        b = scan(offsets=(0.0,), seeds=2, random_seed=123, max_iter=8)
        self.assertEqual(a["status"], "SCAN_COMPLETE_NOT_A_GLOBAL_INFEASIBILITY_CERTIFICATE")
        self.assertEqual(a, b)
        self.assertEqual(len(a["records"]), 1)
        self.assertEqual(len(a["records"][0]["trials"]), 2)


if __name__ == "__main__":
    unittest.main()
