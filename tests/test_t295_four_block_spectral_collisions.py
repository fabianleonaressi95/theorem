import unittest

from audits.t295_four_block_spectral_collisions import audit


class T295FourBlockSpectralCollisionTests(unittest.TestCase):
    def test_exact_collision_audit_and_block_dimensions(self):
        result = audit()
        self.assertEqual(result["block_dimensions"], {
            "S_plus_g_plus": 24, "S_plus_g_minus": 12,
            "S_minus_g_plus": 12, "S_minus_g_minus": 16,
        })
        self.assertEqual(
            result["cross_block_collisions"]["S_minus_g_plus__S_minus_g_minus"]["relation"],
            "identical moving degree-8 factor",
        )

    def test_all_nonidentical_pairs_have_exact_real_root_isolators(self):
        collisions = audit()["cross_block_collisions"]
        for key, value in collisions.items():
            if value["relation"] == "non-identical moving factors":
                self.assertTrue(value["resultant_after_removing_t_zero"])
                self.assertTrue(value["real_collision_parameter_intervals"])
                for interval in value["real_collision_parameter_intervals"]:
                    self.assertIn("lower", interval)
                    self.assertIn("upper", interval)


if __name__ == "__main__":
    unittest.main()
