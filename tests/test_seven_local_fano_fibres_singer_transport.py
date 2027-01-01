import unittest
from scripts.audits.seven_local_fano_fibres_singer_transport import audit


class TestSevenLocalFanoFibresSingerTransport(unittest.TestCase):
    def test_exact_fibre_transport(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["local_fibres"], 7)
        self.assertTrue(result["singer_transport"]["seventh_power_identity"])
        self.assertEqual(result["singer_transport"]["T386_7_weighted_action"], "EXACT_CERTIFICATE")
        self.assertEqual(result["singer_transport"]["weighted_chain_intertwining_identities"], 2)
        self.assertTrue(result["singer_transport"]["weighted_B7_Q6_fibre_intertwining"])
        hodge = result["standard_Q6_cubical_Hodge"]
        self.assertFalse(hodge["fibre_module_Hodge_invariant"])
        self.assertEqual(hodge["Hodge_residual_rank"], 2)
        self.assertFalse(hodge["compressed_Hodge_commutes_with_Singer"])
        self.assertEqual(hodge["compressed_Hodge_commutator_rank"], 14)
        closure = result["Hodge_Krylov_closure"]
        self.assertEqual(closure["dimension"], 16)
        self.assertTrue(closure["stabilizes_after_first_Hodge_image"])
        self.assertTrue(closure["Hodge_invariant"])
        self.assertFalse(closure["Singer_extension_preserving_Delta2_relations"])
        self.assertEqual(closure["relation_space_rank_after_candidate_shift"], 24)
        self.assertEqual(closure["original_relation_space_rank"], 16)
        self.assertTrue(result["b7_q6_map"]["mod2_image_nonzero"])


if __name__ == "__main__":
    unittest.main()
