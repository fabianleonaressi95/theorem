import unittest

import numpy as np

from audits.jitterbug_gray_kinematics import (
    cuboctahedron, tetrahedral_group, orbit_data, configs,
    jitterbug_path_collapse_safe,
)


class TestJitterbugCollapseSafePath(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.V0 = cuboctahedron()
        cls.A, cls.Qs = orbit_data(cls.V0, tetrahedral_group())

    def test_large_step_cannot_skip_interior_collapse(self):
        lengths = []
        for ds in (0.06, 0.03, 0.015):
            path = jitterbug_path_collapse_safe(
                self.V0, self.A, self.Qs, ds=ds,
                collapse_tol=0.03, max_probe_step=0.001)
            self.assertGreater(len(path), 1)
            self.assertTrue(np.all(np.isfinite(path)))
            lengths.append(float(np.linalg.norm(np.diff(path, axis=0), axis=1).sum()))
        rel = abs(lengths[0] - lengths[-1]) / lengths[-1]
        self.assertLess(rel, 5e-3, msg=f"collapse-safe path lengths: {lengths}")

    def test_terminal_frame_is_at_collapse_boundary(self):
        path = jitterbug_path_collapse_safe(
            self.V0, self.A, self.Qs, ds=0.06,
            collapse_tol=0.03, max_probe_step=0.001)
        W = configs(path[-1:], self.A)[0]
        D = np.linalg.norm(W[:, None, :] - W[None, :, :], axis=-1)
        np.fill_diagonal(D, np.inf)
        self.assertGreaterEqual(float(D.min()), 0.03 - 2e-6)
        self.assertLess(float(D.min()), 0.03 + 2e-4)


if __name__ == "__main__":
    unittest.main()
