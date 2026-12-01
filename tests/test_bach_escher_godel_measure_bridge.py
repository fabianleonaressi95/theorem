import unittest

from audits.bach_escher_godel_measure_bridge import (
    bernoulli_segment_law,
    run_reused_laws_audit,
)


class TestBachEscherGodelMeasureBridge(unittest.TestCase):
    def test_existing_walsh_and_hypercube_laws_are_reused(self):
        result = run_reused_laws_audit()
        self.assertTrue(result["Walsh_filtration"]["nested_identity_verified"])
        self.assertTrue(result["hypercube_Laplacian"]["verified"])
        for j, record in result["Walsh_filtration"]["levels"].items():
            self.assertTrue(record["idempotent"])
            self.assertTrue(record["symmetric"])
            self.assertEqual(record["rank"], record["expected_rank"])

    def test_stored_antitwin_and_antipodal_maps_are_the_known_bit_flips(self):
        result = run_reused_laws_audit()
        self.assertEqual(
            result["stored_symmetries"]["Pi_AT"]["detail"]["flipped_columns_0based"],
            [3, 4, 5],
        )
        self.assertEqual(
            result["stored_symmetries"]["Q6_antipodal"]["detail"]["flipped_columns_0based"],
            [0, 1, 2, 3, 4, 5],
        )

    def test_exact_bernoulli_moments_and_cumulants(self):
        law = bernoulli_segment_law()
        self.assertEqual(law["even_moments"]["2"], "1/12")
        self.assertEqual(law["even_moments"]["4"], "1/80")
        self.assertEqual(law["cumulants"]["kappa2"], "1/12")
        self.assertEqual(law["cumulants"]["kappa4"], "-1/120")
        self.assertEqual(law["cumulants"]["kappa6"], "1/252")
        self.assertEqual(law["cumulants"]["kappa8"], "-1/240")

    def test_existing_d4_weighted_hodge_laws_are_explicitly_linked(self):
        result = run_reused_laws_audit()
        laws = result["D4_orbit_measure_laws"]
        self.assertEqual(laws["edge_orbit_counts"]["unoriented_edges"], 256)
        self.assertIn("Reynolds", laws)
        self.assertIn("weighted_Hodge", laws)
        self.assertIn("not assigned", laws["face_boundary"])


if __name__ == "__main__":
    unittest.main()
