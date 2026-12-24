#!/usr/bin/env python3
"""Tests for T276-D0 consolidation (exact re-certification of T276-B/C)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class TestT276D0Consolidation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276d0_consolidation import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"], "PASS_T276D0_CONSOLIDATION")

    def test_d01_period7(self):
        p = self.d["D0_1_period7"]
        self.assertTrue(p["additive_dft_abs2_rational"])
        comp = p["character_decomposition"]
        self.assertEqual(comp["zero_components"], [0, 2, 3, 4])
        self.assertTrue(all(comp["all_six_checks"].values()))
        gs = p["gauss_sums"]
        self.assertTrue(gs["tau_norm2_is_seven"])
        self.assertTrue(gs["phase_identity_exact"])
        self.assertTrue(gs["root_number_relation_exact"])

    def test_d02_spectra(self):
        f = self.d["D0_2_spectra"]["fano"]
        self.assertEqual(f["charpoly_factored"], "(x - 9)*(x - 2)**6")
        self.assertTrue(f["NNt_equals_2I_plus_J"])
        self.assertFalse(f["sqrt7_present"])
        h = self.d["D0_2_spectra"]["heawood"]
        self.assertEqual(h["charpoly_factored"],
                         "(x - 3)*(x + 3)*(x**2 - 2)**6")
        self.assertTrue(h["sqrt2_present"])
        self.assertFalse(h["sqrt7_present"])

    def test_d03_moments(self):
        m = self.d["D0_3_moments"]
        expected = {"I": "1/5", "J": "77/375", "CO": "5/24",
                    "O": "1/3", "C60": "1/5"}
        for name, fp4 in expected.items():
            self.assertTrue(m[name]["centroid_zero"], name)
            self.assertEqual(m[name]["frame_potential_2"], "1/3", name)
            self.assertEqual(m[name]["frame_potential_4"], fp4, name)

    def test_d04_jessen_rigidity(self):
        j = self.d["D0_4_jessen_rigidity"]
        self.assertEqual(j["rank_over_Q"], 29)
        self.assertEqual(j["nullity"], 7)
        self.assertEqual(j["mechanism_nullity_of_stacked"], 1)
        self.assertEqual(j["self_stress_nullity"], 1)
        self.assertTrue(j["mechanism_verified_Ru0_and_perp"])
        self.assertTrue(j["self_stress_verified"])
        self.assertTrue(j["maxwell"])
        self.assertEqual(j["long_edges_d2_16"], 6)
        self.assertEqual(j["edges"], 30)

    def test_d05_partitions(self):
        p = self.d["D0_5_partitions"]
        self.assertEqual(p["s6_order"], 720)
        self.assertEqual(p["a5_image_order"], 60)
        self.assertEqual(p["a5_kernel_size"], 1)
        self.assertLess(p["max_a5_elements_preserving_any_partition"], 60)
        self.assertIn("does NOT preserve", p["obstruction"])

    def test_d06_q6_reconciliation(self):
        q = self.d["D0_6_q6_reconciliation"]
        self.assertTrue(q["graph_laplacian"]["identical"])
        self.assertTrue(q["cubical_hodge_delta0"]["equals_graph_laplacian"])
        self.assertEqual(q["cubical_hodge_delta0"]["max_abs_diff"], 0.0)
        self.assertEqual(q["fourth_moment_conventions"]
                         ["cross_check_max_rel_err"], 0.0)

    def test_epistemic_labels(self):
        es = self.d["epistemic_summary"]
        self.assertIn("EXACT_CERTIFICATE", es["D0_4"])
        self.assertIn("OPEN", es["D0_4"])
        self.assertIn("EXACT_CERTIFICATE", es["D0_3"])


if __name__ == "__main__":
    unittest.main()
