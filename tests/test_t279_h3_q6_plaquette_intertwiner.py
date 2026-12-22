import unittest

from audits.t279_h3_q6_plaquette_intertwiner import audit


class T279H3Q6PlaquetteIntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_h3_and_q6_sizes(self):
        self.assertEqual(self.result["group"]["order"], 120)
        self.assertEqual(self.result["Q6"], {
            "vertices": 64, "edges": 192, "square_faces": 240
        })
        self.assertEqual(self.result["group"]["coxeter_pair_product_orders"], (5, 3, 2))

    def test_regular_h3_module_embeds_in_q6_square_chains(self):
        item = self.result["intertwiner"]
        self.assertEqual(item["shape"], [240, 120])
        self.assertEqual(item["rank_mod_prime"], 120)
        self.assertTrue(item["rational_full_column_rank"])
        self.assertTrue(item["equivariant_for_full_H3"])
        self.assertTrue(item["boundary_equivariance_checked_on_Coxeter_generators"])

    def test_polar_normalization_isometric(self):
        self.assertTrue(self.result["intertwiner"]["isometric_after_polar_normalization"])

    def test_direct_operator_identity_is_refuted_exactly(self):
        item = self.result["operator_comparison"]
        self.assertEqual(item["trace_F_Q6"], 4)
        self.assertEqual(item["trace_LH3_squared_over_240"], 6)
        witness = item["first_exact_entry_mismatch"]
        self.assertIsNotNone(witness)
        self.assertNotEqual(witness["pullback_entry"], witness["H3_laplacian_square_entry"])
        self.assertEqual(item["direct_operator_identity"], "REFUTED")
        self.assertEqual(item["isometric_compression_identity"], "REFUTED")

    def test_epistemic_boundaries(self):
        status = self.result["epistemic_status"]
        self.assertEqual(status["H3_regular_module_embeds_in_oriented_Q6_square_chains"], "EXACT_CERTIFICATE")
        self.assertEqual(status["direct_Q6_face_energy_equals_H3_quadratic_term"], "REFUTED")
        self.assertEqual(status["a canonical seed/operator intertwiner with a derived physical normalization"], "OPEN")


if __name__ == "__main__":
    unittest.main()
