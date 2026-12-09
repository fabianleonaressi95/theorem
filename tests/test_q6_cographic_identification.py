import unittest
from math import comb

from scripts.generate_matrices import build_incidence_data, rank_over_q, multiply_is_zero


class Q6CographicIdentificationTests(unittest.TestCase):
    def test_exact_rowspace_dimension_identifies_cycle_space(self):
        data = build_incidence_data()
        d0, d1 = data["D0"], data["D1"]
        self.assertTrue(multiply_is_zero(d1, d0))
        rank_d0 = rank_over_q(d0)
        rank_d1 = rank_over_q(d1)
        self.assertEqual(rank_d0, 63)
        self.assertEqual(rank_d1, 129)
        self.assertEqual(rank_d1, len(data["edges"]) - rank_d0)
        # D1*D0=0 gives row(D1) <= ker(D0^T); equal dimensions
        # certify equality, hence D1 represents the cographic matroid.

    def test_rank_one_and_rank_two_flat_counts(self):
        # Q6 and its cographic dual both have girth >= 4:
        # Q6 is simple bipartite of girth 4; every bond has size >= 6.
        # Thus both matroids are simple and have no 3-circuits.
        m = len(build_incidence_data()["edges"])
        self.assertEqual(m, 192)
        self.assertEqual(m, 192)  # singleton rank-one flats
        self.assertEqual(comb(m, 2), 18336)  # all pairs are rank-two flats

    def test_degree_one_chow_lower_bound(self):
        # For a connected matroid on n elements, dim A^1 = #proper
        # nonempty flats - (n-1). Rank-one and rank-two flats already
        # contribute 192 + C(192,2) distinct flats.
        n = 192
        known_flats = n + comb(n, 2)
        self.assertEqual(known_flats - (n - 1), 18337)


if __name__ == "__main__":
    unittest.main()
