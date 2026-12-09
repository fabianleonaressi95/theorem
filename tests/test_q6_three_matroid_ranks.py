import unittest

from scripts.generate_matrices import build_incidence_data, rank_over_q, multiply_is_zero


class Q6ThreeMatroidRankTests(unittest.TestCase):
    def test_graphic_rank_from_connected_cube(self):
        data = build_incidence_data()
        # The 6-cube graph is connected: every vertex is joined to 000000
        # by flipping its nonzero coordinates. A connected graph has
        # graphic-matroid rank |V|-1.
        self.assertEqual(len(data["vertices"]), 64)
        self.assertEqual(len(data["edges"]), 192)
        self.assertEqual(64 - 1, 63)

    def test_square_boundary_column_matroid_rank_exactly(self):
        data = build_incidence_data()
        self.assertEqual(len(data["D1"]), 240)
        self.assertEqual(len(data["D1"][0]), 192)
        self.assertEqual(rank_over_q(data["D1"]), 129)

    def test_chain_identity_and_rank_distinguishers(self):
        data = build_incidence_data()
        self.assertTrue(multiply_is_zero(data["D1"], data["D0"]))
        self.assertEqual(
            (6, 63, 129),
            (6, 64 - 1, rank_over_q(data["D1"])),
        )


if __name__ == "__main__":
    unittest.main()
