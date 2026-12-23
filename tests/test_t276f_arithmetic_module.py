#!/usr/bin/env python3
"""Tests for T276-F arithmetic module (Eisenstein/Dirichlet/Dedekind/DH,
GL(3,2)-Fano certificate, special functions at the golden ratio)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class TestT276FArithmeticModule(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276f_arithmetic_module import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"], "PASS_T276F_ARITHMETIC_MODULE")

    def test_step1_f3_recovered(self):
        s1 = self.d["step1_f3_recovered"]
        self.assertIn("EXACT_CERTIFICATE", s1["status"])
        self.assertIn("alpha", s1)

    def test_step2_fourier_separation(self):
        s2 = self.d["step2_fourier_separation"]
        self.assertIn("additive", s2)
        self.assertIn("multiplicative", s2)
        self.assertIn("warning", s2)

    def test_step3_eisenstein(self):
        e = self.d["step3_eisenstein"]
        self.assertEqual(e["N(2-omega)"], 7)
        self.assertIn("7 = (2-omega)", e["factorization_7"])
        self.assertIn("1 mod 3", e["splitting"])

    def test_step4_gl32_fano_action(self):
        g = self.d["step4_gl32_fano"]
        self.assertEqual(g["gl32_order"], 168)
        self.assertEqual(g["induced_perms_on_F7_distinct"], 168)
        self.assertTrue(g["transitive_on_7_points"])
        self.assertTrue(g["two_transitive_on_ordered_pairs"])
        self.assertEqual(g["ordered_pair_orbit_size"], 42)
        self.assertEqual(g["affine_perms_inside_action"], 21)
        self.assertTrue(g["singer_A_is_translation_x+1"])

    def test_step5_dedekind_L(self):
        s5 = self.d["step5_dedekind_L"]
        self.assertIsInstance(s5, dict)

    def test_step7_dh_cubic_forms_cited(self):
        dh = self.d["step7_dh_cubic_forms"]
        self.assertEqual(dh["status"], "CITED")

    def test_step8_special_functions_golden(self):
        s = self.d["step8_special_functions_golden"]
        self.assertLess(float(s["digamma_inv_phi"]["abs_diff"]), 1e-25)
        self.assertLess(float(s["beta_golden"]["abs_diff"]), 1e-30)
        self.assertLess(float(s["cotangent_zeta"]["abs_diff"]), 1e-100)
        self.assertTrue(s["eta_distinction"]["match"])


if __name__ == "__main__":
    unittest.main()
