import unittest

from scripts.audit_t146_dodecahedron_q6_dual_barycentre import PSI_SG, dual_data
from audits.dodeca_icosa_q6_a5_vertex_lift import audit_a5_vertex_lift, a5_equivariant_q6_codes


class TestA5EquivariantQ6VertexLift(unittest.TestCase):
    def test_exact_a5_orbit_and_icosahedral_graph_embedding(self):
        _, faces, _, edges, _, _ = dual_data(PSI_SG)
        result = audit_a5_vertex_lift(faces)
        self.assertEqual(result["group_order"], 60)
        self.assertEqual(result["orbit_size"], 12)
        self.assertEqual(result["base_stabilizer_order"], 5)
        self.assertTrue(result["all_60_group_elements_equivariant"])
        self.assertEqual(result["equivariance_failures"], 0)
        self.assertEqual(result["icosahedral_edge_count"], 30)
        self.assertEqual(result["hamming_two_edge_count"], 30)
        self.assertTrue(result["icosahedral_graph_equals_induced_hamming_two_graph"])
        self.assertEqual(result["antipodal_code_pairs"], 6)
        self.assertEqual(len(set(a5_equivariant_q6_codes())), 12)


if __name__ == "__main__":
    unittest.main()
