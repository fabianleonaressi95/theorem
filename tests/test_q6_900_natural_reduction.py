import unittest

from scripts.audit_q6_900_natural_reduction import build_audit


class TestQ6900NaturalReductionAudit(unittest.TestCase):
    def test_exact_fano_orbit_counts(self):
        data = build_audit()
        counts = data["exact_counts"]
        self.assertEqual(counts["GL3_2_order"], 168)
        self.assertEqual(counts["character_stabilizer_order"], 24)
        self.assertEqual(counts["mixed_orbit_A"], 12)
        self.assertEqual(counts["mixed_orbit_B"], 12)
        self.assertEqual(counts["global_character_one_candidates"], 32)

    def test_eye_swap_exchanges_the_two_mixed_orbits(self):
        symmetry = build_audit()["symmetry"]
        self.assertTrue(symmetry["eye_swap_maps_A_to_B"])
        self.assertFalse(symmetry["A_alone_eye_swap_invariant"])
        self.assertFalse(symmetry["B_alone_eye_swap_invariant"])
        self.assertTrue(symmetry["mixed_union_eye_swap_invariant"])

    def test_900_is_exact_arithmetic_but_not_yet_a_reduction(self):
        data = build_audit()
        self.assertEqual(data["exact_counts"]["proposed_product"], 900)
        factorization = data["factorization"]
        self.assertEqual(factorization["arithmetic_status"], "EXACT")
        self.assertFalse(factorization["canonical_900_resource_set"])
        self.assertFalse(factorization["bijection_to_dqi_resources"])
        self.assertFalse(factorization["semantics_preserving_dqi_reduction"])

    def test_canonicality_gaps_are_explicit(self):
        status = build_audit()["epistemic_status"]
        self.assertEqual(status["canonical_rank5_syndrome_subspace"], "OPEN")
        self.assertEqual(status["canonical_12_orbit_selector"], "OPEN")
        self.assertEqual(status["Q6_to_DQI_900_resource_bijection"], "OPEN")


if __name__ == "__main__":
    unittest.main()
