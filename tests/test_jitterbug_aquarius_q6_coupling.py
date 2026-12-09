import unittest
import numpy as np

from audits.aquarius_q6_em_bridge import D0, D1
from audits.jitterbug_aquarius_q6_coupling import (
    solve_q6_time_domain_rl, run_coupled_audit,
)


class JitterbugAquariusCouplingTests(unittest.TestCase):
    def setUp(self):
        self.faces = np.arange(8)
        self.n_edges = D0.shape[0]
        self.r = 1.0 + 1e-3*np.arange(self.n_edges)
        C = D1[self.faces, :].T.astype(float)
        w = C[:, 0] + 0.5*C[:, 1]
        self.L = 0.02*np.eye(self.n_edges) + 0.005*np.outer(w, w)

    def test_energy_balance_kcl_and_linearity(self):
        t = np.array([0.0, 0.01, 0.023, 0.04, 0.061])
        motion = np.zeros((4, 8))
        source = np.tile(np.sin(2*np.pi*3*t[:-1])[:, None], (1, 8))*1e-3
        out = solve_q6_time_domain_rl(t, motion, source, self.r, self.L, self.faces)
        total = out["total"]
        self.assertLess(total["kcl_max_residual_A"], 1e-12)
        self.assertLess(total["energy_balance_abs_error_J"], 1e-12)
        self.assertGreater(total["joule_dissipation_J"], 0.0)
        self.assertLess(out["current_superposition_max_residual_A"], 1e-12)
        self.assertGreater(np.max(np.abs(out["source_time_variation_contribution"]["loop_currents_A"])), 0.0)

    def test_actual_jitterbug_to_q6_pipeline(self):
        out = run_coupled_audit(ds=0.32, source_segments=64)
        self.assertEqual(out["loop_count"], 8)
        self.assertEqual(out["panel_count"], 8)
        self.assertGreater(out["geometry_source"]["max_source_time_emf_V"], 0.0)
        self.assertLess(out["total"]["energy_balance_abs_error_J"], 1e-10)
        self.assertLess(out["current_superposition_max_residual_A"], 1e-10)


if __name__ == "__main__":
    unittest.main()
