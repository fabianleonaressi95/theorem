import unittest

from scripts.audits.q6_fano_heawood_cellular_sheaf_bridge import (
    build_audit, fano_data, matmul, transpose,
)


class TestQ6FanoHeawoodCellularSheafBridge(unittest.TestCase):
    def test_fano_incidence_identity(self):
        _, _, b = fano_data()
        self.assertEqual(
            matmul(b, transpose(b)),
            [[1 + 2 * int(i == j) for j in range(7)] for i in range(7)],
        )

    def test_exact_bridge_and_split_section(self):
        result = build_audit()
        self.assertEqual(result["rank_pi_over_Q"], 7)
        self.assertEqual(result["kernel_pi_dimension"], 57)
        self.assertEqual(result["q_chain_map"], "PASS exact")
        self.assertEqual(result["section_chain_map"], "PASS exact")
        self.assertEqual(result["H1_kernel_dimension_over_Q"], 98)

    def test_graph_connectivity_and_cycle_ranks(self):
        result = build_audit()
        self.assertEqual(result["expanded_graph"]["components"], 1)
        self.assertEqual(result["Heawood_graph"]["components"], 1)
        self.assertEqual(result["expanded_graph"]["cycle_rank"], 106)
        self.assertEqual(result["Heawood_graph"]["cycle_rank"], 8)

    def test_constant_sheaf_cochain_maps_commute(self):
        self.assertTrue(build_audit()["constant_coefficient_cochain_maps_commute"])

    def test_coefficient_homology_dimensions(self):
        result = build_audit()["coefficient_H2_dimensions_if_b2_Q6_111"]
        self.assertEqual(result, {"source": 7104, "target": 777, "kernel": 6327})


if __name__ == "__main__":
    unittest.main()
