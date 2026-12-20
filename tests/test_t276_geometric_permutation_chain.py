#!/usr/bin/env python3
"""Tests for T276 geometric permutation chain + T276-A2 arithmetic
bridge + T276-B Jessen rigidity/Stott family."""
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class TestT276Chain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276_geometric_permutation_chain import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"],
                         "PASS_T276_GEOMETRIC_PERMUTATION_CHAIN")

    def test_jessen_counts(self):
        j = self.d["jessen_independent"]
        self.assertEqual((j["vertices"], j["edges"], j["triangles"]),
                         (12, 30, 20))
        self.assertEqual(j["short_edges_sqrt6"], 24)
        self.assertEqual(j["long_edges_4"], 6)
        self.assertEqual(j["infinitesimal_internal_dof"], 1)

    def test_jessen_dihedrals(self):
        j = self.d["jessen_independent"]
        self.assertEqual(j["dihedral_signed_census"], {"-90.0": 6, "90.0": 24})
        self.assertEqual(
            j["dihedral_by_edge_length"]["long_4"], {"-90.0": 6})
        self.assertEqual(
            j["dihedral_by_edge_length"]["short_sqrt6"], {"90.0": 24})

    def test_group_orders(self):
        o = self.d["group_comparisons"]["orders"]
        self.assertEqual(o["O_Oh_on_vertices"], 48)
        self.assertEqual(o["CO_Oh_on_vertices"], 48)
        self.assertEqual(o["I_rot_A5"], 60)
        self.assertEqual(o["I_full_Ih"], 120)
        self.assertEqual(o["J_Th_on_vertices"], 24)
        self.assertEqual(o["C60_rot_A5"], 60)
        self.assertEqual(o["600cell_2I_regular"], 120)

    def test_icosahedral_survival(self):
        s = self.d["group_comparisons"]["icosahedral_survival_in_J"]
        self.assertEqual(s["preserving_J_geometry"], 24)

    def test_chain_classifications(self):
        c = self.d["chain_classification"]
        self.assertTrue(c["O_to_CO"]["evidence"]
                        ["co_vertices_are_o_edge_midpoints"])
        self.assertTrue(c["I_to_J"]["graph_isomorphic"])
        self.assertFalse(c["I_to_J"]["similar"])
        self.assertFalse(c["CO_to_I"]["similar"])

    def test_q6_orbits(self):
        q = self.d["q6_bridge"]
        self.assertEqual(sorted(q["orbit_sizes_on_64_states"]),
                         [1, 1, 6, 6, 10, 10, 15, 15])
        self.assertEqual(sum(q["orbit_sizes_on_64_states"]), 64)
        self.assertTrue(q["hamming_preserved_all_states"])
        self.assertTrue(q["commutes_with_bitwise_complement"])
        self.assertEqual(q["kernel_size_on_six_subgroups"], 1)


class TestT276A2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276a_arithmetic_bridge import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"], "PASS_T276A_ARITHMETIC_BRIDGE")

    def test_fano_difference_set(self):
        f = self.d["E_dh_period7_fano"]["fano_difference_set"]
        self.assertTrue(f["steiner_axioms_verified"])
        self.assertIsNotNone(f["isomorphism_to_repo_fano"])
        self.assertEqual(len(f["lines"]), 7)

    def test_gauss_sums(self):
        for v in self.d["D_eisenstein_fields_gauss"]["gauss_sums_mod7"].values():
            self.assertAlmostEqual(v["abs_squared"], 7.0, places=8)

    def test_class_number_one(self):
        for name, f in self.d["D_eisenstein_fields_gauss"][
                "real_quadratic_fields"].items():
            self.assertTrue(f["class_number_one_certificate"], name)

    def test_eisenstein_norm_7(self):
        self.assertEqual(
            self.d["D_eisenstein_fields_gauss"]["N_of_2_minus_omega"], 7)

    def test_dh_no_euler_product(self):
        self.assertFalse(self.d["E_dh_period7_fano"]
                         ["euler_product_obstruction"]["equal"])

    def test_root_field_refutation(self):
        # Jessen squared distances include 14 -> sqrt(14) needed,
        # outside Q(sqrt2,sqrt3,sqrt5)
        j = self.d["A_distance_fields_and_moments"]["J"]
        self.assertIn("14", j["integer_squared_distances_squarefree_parts"])
        self.assertIn("6", j["integer_squared_distances_squarefree_parts"])

    def test_q6_operator_noncommuting(self):
        fq = self.d["F_q6_trigram_fourier"]
        self.assertGreater(
            fq["commutator_with_Q6_laplacian_frobenius"], 1.0)
        self.assertGreater(
            fq["commutator_with_complement_frobenius"], 1.0)
        self.assertLess(fq["unitarity_error"], 1e-8)


class TestT276B(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276b_jessen_rigidity import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"], "PASS_T276B_JESSEN")

    def test_rigidity(self):
        r = self.d["jessen_rigidity"]
        self.assertEqual(r["rank"], 29)
        self.assertEqual(r["nullity"], 7)
        self.assertEqual(r["infinitesimal_mechanisms"], 1)
        self.assertEqual(r["self_stress_dimension"], 1)

    def test_self_stress_signs(self):
        p = self.d["jessen_rigidity"]["stress_pattern"]
        self.assertTrue(p["short_all_same_sign"])
        self.assertTrue(p["long_all_same_sign"])
        self.assertTrue(p["opposite_signs"])

    def test_dehn_zero_and_volume(self):
        d = self.d["dehn_and_volume"]
        self.assertIn("ZERO", d["dehn_invariant"])
        self.assertAlmostEqual(d["jessen_volume_numeric"], 20.0, places=6)

    def test_stott_family(self):
        s = self.d["stott_coxeter_family"]
        self.assertEqual(s["landmarks"]["cuboctahedron"], 1.0)
        self.assertEqual(s["landmarks"]["jessen"], 2.0)
        # icosahedron at s = phi
        self.assertAlmostEqual(s["icosahedron_s_numeric"],
                               (1 + math.sqrt(5)) / 2, places=2)
        self.assertTrue(
            all(r["num_vertices"] == 12 for r in s["sample_scan"]))


class TestT276C(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from scripts.audits.t276c_functional_arithmetic import audit
        cls.d = audit()

    def test_status(self):
        self.assertEqual(self.d["status"], "PASS_T276C_FUNCTIONAL_ARITHMETIC")

    def test_th_action(self):
        a = self.d["A_jessen_th_action"]
        self.assertEqual(a["th_order"], 24)
        self.assertTrue(a["stress_invariant"])
        self.assertTrue(a["mechanism_is_1dim_rep"])

    def test_period7_characters(self):
        b = self.d["B_period7_decomposition"]
        # DH period-7 coefficients live purely in the order-6 character
        # sector (m1, m5 conjugate pair)
        self.assertEqual(sorted(b["nonzero_character_components"]),
                         ["m1", "m5"])

    def test_incidence_spectra(self):
        c = self.d["C_incidence_spectra"]
        self.assertEqual(c["fano_incidence_unique"], [2.0, 9.0])
        self.assertTrue(c["heawood_sqrt2_present"])

    def test_q6_sector_mixing(self):
        d = self.d["D_q6_operators"]
        self.assertFalse(d["laplacian_preserves_sectors"])
        self.assertGreater(d["laplacian_boundary_mixed_block_norm"], 0)

    def test_fourth_order_discriminates(self):
        e = self.d["E_fourth_order_invariants"]
        self.assertNotAlmostEqual(e["J"]["frame_potential_4"],
                                  e["I"]["frame_potential_4"])
        # all solids share the same second-order frame potential
        for k in ("O", "CO", "I", "J", "C60"):
            self.assertAlmostEqual(e[k]["frame_potential_2"], 1/3,
                                   places=9)

    def test_chord_law(self):
        f = self.d["F_chord_operator"]
        self.assertTrue(f["equals_phi"])
        for k, v in f.items():
            if k.startswith("theta_"):
                self.assertLess(v["DeltaTD_minus_scalarI_max"], 1e-12)


if __name__ == "__main__":
    unittest.main()
