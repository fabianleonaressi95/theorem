import unittest

from scripts.audit_q6_connected_octahedral_chain_64_tetrahedra import (
    audit,
    build_quotient,
)


class TestQ6ConnectedOctahedralChain(unittest.TestCase):
    def test_exact_q6_cell_count_and_connected_dual(self):
        tetrahedra, pairings = build_quotient()
        result = audit()
        self.assertEqual(len(tetrahedra), 64)
        self.assertEqual(len(pairings), 7)
        self.assertTrue(result["tetrahedron_dual_graph_connected"])

    def test_exact_face_incidence_and_f_vector(self):
        result = audit()
        self.assertEqual(result["interior_shared_faces"], 103)
        self.assertEqual(result["boundary_triangles"], 50)
        self.assertEqual(result["nonmanifold_faces"], 0)
        self.assertEqual(result["f_vector_V_E_F_T"], (35, 123, 153, 64))
        self.assertEqual(result["euler_characteristic"], 1)

    def test_all_vertex_and_edge_links_are_manifold_links(self):
        result = audit()
        self.assertTrue(result["all_vertex_links_are_disks_or_spheres"])
        self.assertEqual(result["vertex_link_types"], {"disk": 27, "sphere": 8})
        self.assertTrue(result["all_edge_links_are_paths_or_cycles"])
        self.assertEqual(result["edge_link_count"], 123)

    def test_boundary_is_a_connected_sphere(self):
        result = audit()
        self.assertEqual(
            result["boundary_surface"],
            {
                "triangles": 50,
                "vertices": 27,
                "edges": 75,
                "connected": True,
                "every_boundary_edge_has_two_triangles": True,
                "euler_characteristic": 2,
                "is_sphere": True,
            },
        )

    def test_face_pairings_reverse_induced_boundary_orientation(self):
        self.assertTrue(audit()["orientable_face_pairings"])

    def test_global_euclidean_embedding_is_not_overclaimed(self):
        self.assertIn("not established", audit()["geometric_global_embedding"])


if __name__ == "__main__":
    unittest.main()
