import unittest

from q6_block_locality_lower_bound import audit_block_locality_lower_bound


class Q6BlockLocalityLowerBoundTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_block_locality_lower_bound()

    def test_exact_fibre_block_sizes(self):
        self.assertEqual(
            self.result["minimum_block_sizes_by_degree"],
            {0: 8, 1: 16, 2: 32},
        )
        for degree in range(3):
            self.assertTrue(
                self.result["degrees"][degree][
                    "all_target_fibres_force_whole_block_membership"
                ]
            )

    def test_degree_zero_fibre_is_not_radius_one_local(self):
        d0 = self.result["degrees"][0]
        self.assertEqual(d0["vertex_fibre_min_pairwise_distance"], 2)
        self.assertEqual(d0["vertex_fibre_max_pairwise_distance"], 6)
        self.assertTrue(
            d0["no_two_distinct_vertices_in_a_fibre_are_adjacent"]
        )
        self.assertEqual(self.result["degree_zero_minimum_block_diameter"], 6)

    def test_section_lifts_are_in_every_fibre(self):
        for degree in range(3):
            self.assertTrue(
                self.result["degrees"][degree][
                    "all_section_lifts_in_their_fibres"
                ]
            )


if __name__ == "__main__":
    unittest.main()
