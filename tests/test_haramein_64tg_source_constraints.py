import unittest
from fractions import Fraction

from scripts.audit_haramein_64tg_source_constraints import (
    audit,
    source_count_audit,
    source_volume_audit,
)


class TestHaramein64TGSourceConstraints(unittest.TestCase):
    def test_exact_volume_decompositions(self):
        result = source_volume_audit()
        self.assertEqual(result["cuboctahedron_a"], Fraction(5, 3))
        self.assertEqual(result["56_tetrahedra_a_over_2"], Fraction(7, 12))
        self.assertEqual(result["24_square_pyramids_a_over_2"], Fraction(1, 2))
        self.assertEqual(result["14_octahedra_a_over_2"], Fraction(7, 12))
        self.assertTrue(result["cuboctahedron_volume_identity"])
        self.assertTrue(result["two_64tg_volume_decompositions_agree"])
        self.assertEqual(result["64tg_volume_coefficient"], Fraction(5, 4))
        self.assertEqual(result["tetrahedral_packing_fraction_64tg"], Fraction(8, 15))
        self.assertEqual(result["tetrahedral_packing_fraction_cuboctahedron"], Fraction(7, 20))

    def test_reported_face_and_graph_counts(self):
        result = source_count_audit()
        self.assertTrue(result["reported_40_plus_24_equals_64"])
        self.assertTrue(result["reported_8_stars_times_8_tetrahedra_equals_64"])
        self.assertEqual(result["cavity_face_incidence_count"], 112)
        self.assertEqual(result["reported_total_tetrahedron_face_incidences"], 256)
        self.assertEqual(result["reported_bare_triangular_faces"], 144)
        self.assertEqual(result["reported_graph_vertices"], 63)
        self.assertEqual(result["reported_graph_segments"], 240)
        self.assertEqual(result["reported_connected_graph_cycle_rank"], 178)

    def test_q6_chain_is_not_mislabeled_as_the_source_geometry(self):
        comparison = audit()["comparison_with_q6_chain"]
        self.assertTrue(comparison["same_tetrahedron_count"])
        self.assertFalse(comparison["same_vertex_count"])
        self.assertFalse(comparison["same_edge_count"])
        self.assertFalse(comparison["same_bare_face_count"])
        self.assertFalse(comparison["candidate_tetrahedra_are_regular"])
        self.assertFalse(comparison["is_same_geometric_model"])


if __name__ == "__main__":
    unittest.main()
