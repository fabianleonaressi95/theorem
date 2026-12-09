import unittest

from scripts.audit_q6_q3xq3_stellated_blocks import audit


class TestQ6Q3xQ3StellatedBlocks(unittest.TestCase):
    def test_q6_baseline_counts(self):
        r = audit()
        self.assertEqual(r["vertices"], 64)
        self.assertEqual(r["edges"], 192)
        self.assertEqual(r["squares"], 240)

    def test_eight_blocks_of_eight(self):
        r = audit()
        self.assertEqual(r["blocks"], 8)
        self.assertEqual(r["vertices_per_block"], [8])
        self.assertEqual(r["internal_edges_per_block"], [12])

    def test_edge_decomposition(self):
        r = audit()
        self.assertEqual(r["internal_edges"], 96)
        self.assertEqual(r["cross_block_edges"], 96)
        self.assertEqual(r["internal_edges"] + r["cross_block_edges"], 192)
        self.assertEqual(r["per_vertex_degree_split_within_cross"], {"3+3": 64})

    def test_parity_and_internal_squares(self):
        r = audit()
        self.assertEqual(r["parity_classes"], {"even": 32, "odd": 32})
        self.assertEqual(r["internal_squares"], 48)


if __name__ == "__main__":
    unittest.main()
