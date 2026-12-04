import unittest
from audits.jitterbug_nine_loop_sensitivity import run_sensitivity_grid

class TestJitterbugNineLoopSensitivity(unittest.TestCase):
    def test_factorial_grid_varies_three_parameters_independently(self):
        report = run_sensitivity_grid(
            source_pitches_m=(5e-5, 1e-4),
            receiver_pitches_m=(5e-5, 1e-4),
            core_radii_m=(1e-4, 2e-4),
            ds=0.24, source_segments=48, source_turns=8,
            receiver_turns=3, triangle_edge_subdivisions=2)
        self.assertEqual(report["method"]["factorial_grid_cases"], 8)
        rows = report["records"]
        self.assertEqual(len(rows), 8)
        self.assertEqual(len({r["source_pitch_m"] for r in rows}), 2)
        self.assertEqual(len({r["receiver_pitch_m"] for r in rows}), 2)
        self.assertEqual(len({r["core_radius_m"] for r in rows}), 2)
        self.assertTrue(all(r["relative_energy_balance_residual"] < 1e-9 for r in rows))
        source_spans = {r["source_pitch_m"]: r["source_pack_axial_span_m"] for r in rows}
        receiver_spans = {r["receiver_pitch_m"]: r["receiver_pack_normal_span_m"] for r in rows}
        self.assertAlmostEqual(source_spans[1e-4] / source_spans[5e-5], 2.0)
        self.assertAlmostEqual(receiver_spans[1e-4] / receiver_spans[5e-5], 2.0)

    def test_grid_rejects_nonpositive_core(self):
        with self.assertRaises(ValueError):
            run_sensitivity_grid(core_radii_m=(0.0,))

if __name__ == "__main__":
    unittest.main()
