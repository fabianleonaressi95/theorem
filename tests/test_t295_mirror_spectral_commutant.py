import unittest

from audits.t295_mirror_spectral_commutant import audit


class T295MirrorSpectralCommutantTests(unittest.TestCase):
    def test_exact_graph_and_overlay_counts(self):
        result = audit()
        self.assertEqual(result["state_space"], {
            "vertices": 64, "q6_edges": 192, "fano_overlay_edges": 21
        })
        self.assertEqual(result["exact_certificates"]["Q6_laplacian_trace"], 384)
        self.assertEqual(result["exact_certificates"]["Fano_laplacian_trace"], 42)

    def test_mirror_involution_and_sector_dimensions(self):
        actions = audit()["actions"]
        self.assertTrue(actions["g_is_involution"])
        self.assertTrue(actions["commute"])
        self.assertEqual(actions["g_fixed_states"], 8)
        self.assertEqual((actions["g_plus_dimension"], actions["g_minus_dimension"]), (36, 28))
        self.assertEqual(actions["joint_eigenspace_dimensions"], {
            "plus_plus": 24, "plus_minus": 12,
            "minus_plus": 12, "minus_minus": 16,
        })
        self.assertTrue(actions["joint_dimensions_sum_to_64"])

    def test_mirror_commutes_with_both_laplacians_exactly(self):
        checks = audit()["laplacian_commutators"]
        self.assertTrue(all(checks.values()))


if __name__ == "__main__":
    unittest.main()
