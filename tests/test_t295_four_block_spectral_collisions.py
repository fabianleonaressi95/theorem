import unittest

from audits.t295_four_block_spectral_collisions import audit


class T295FourBlockSpectralCollisionTests(unittest.TestCase):
    def test_exact_collision_audit_and_block_dimensions(self):
        result = audit()
        self.assertEqual(result["block_dimensions"], {
            "S_plus_g_plus": 24, "S_plus_g_minus": 12,
            "S_minus_g_plus": 12, "S_minus_g_minus": 16,
        })
        self.assertEqual(result["degree_eight_factor_counts"], {
            "S_plus_g_plus": 2, "S_plus_g_minus": 1,
            "S_minus_g_plus": 1, "S_minus_g_minus": 1,
        })
        self.assertEqual(set(result["persistent_common_factor_pairs"]), {
            "S_plus_g_plus#2__S_plus_g_minus#1",
            "S_minus_g_plus#1__S_minus_g_minus#1",
        })

    def test_all_nonidentical_cross_block_pairs_have_exact_real_root_isolators(self):
        collisions = audit()["cross_block_collisions"]
        self.assertEqual(len(collisions), 9)
        for value in collisions.values():
            if value["relation"] == "non-identical moving factors":
                self.assertTrue(value["resultant_after_removing_t_zero"])
                self.assertTrue(value["real_collision_parameter_intervals"])
                for interval in value["real_collision_parameter_intervals"]:
                    self.assertIn("lower", interval)
                    self.assertIn("upper", interval)
                    self.assertIn("multiplicity", interval)
            else:
                self.assertEqual(value["relation"], "identical moving degree-8 factor")


if __name__ == "__main__":
    unittest.main()
