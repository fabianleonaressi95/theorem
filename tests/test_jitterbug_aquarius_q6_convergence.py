import unittest

import numpy as np

from audits.jitterbug_aquarius_q6_convergence import temporal_refinement_report


class CoupledRLConvergenceTests(unittest.TestCase):
    def test_trapezoidal_time_refinement_on_fixed_forcing(self):
        times = np.array([0.0, 0.013, 0.031, 0.052, 0.08])
        motion = np.zeros((4, 8))
        source = np.column_stack([
            1e-3*np.sin(2*np.pi*3*times[:-1] + phase)
            for phase in np.linspace(0.0, 1.0, 8)
        ])
        report = temporal_refinement_report({
            "times_s": times,
            "panel_emf_motion_V": motion,
            "panel_emf_source_V": source,
        }, factors=(1, 2, 4, 8, 16, 32))
        self.assertEqual(report["reference_factor"], 32)\n        levels = report["levels"]
        errors = [levels[k]["final_current_error_vs_finest_A"]
                  for k in (1, 2, 4, 8, 16)]
        self.assertTrue(all(np.isfinite(errors)))
        self.assertTrue(all(a > b for a, b in zip(errors, errors[1:])))
        self.assertLess(levels[32]["energy_balance_abs_error_J"], 1e-12)


if __name__ == "__main__":
    unittest.main()
