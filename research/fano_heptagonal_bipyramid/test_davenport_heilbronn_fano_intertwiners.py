import unittest
import davenport_heilbronn_fano_intertwiners as m


class T363IntertwinerTests(unittest.TestCase):
    def test_group_order(self):
        self.assertEqual(len(m.gl2_f2()), 6)

    def test_module_dimensions(self):
        self.assertEqual((4, 7), (m.audit()["cubic_module_dimension"],
                                  m.audit()["Fano_permutation_module_dimension"]))

    def test_hom_dimensions_exact(self):
        result = m.audit()
        self.assertEqual(result["Hom_cubic_to_Fano_dimension"], 3)
        self.assertEqual(result["Hom_Fano_to_cubic_dimension"], 3)

    def test_forward_maps_factor_through_b_plus_c(self):
        self.assertTrue(m.audit()["all_forward_maps_factor_through_b_plus_c"])

    def test_reverse_maps_land_in_invariant_line(self):
        self.assertTrue(m.audit()["all_reverse_maps_land_in_trivial_line_span_0110"])

    def test_cubic_invariant_vector(self):
        self.assertTrue(m.audit()["cubic_vector_0110_is_GL2_invariant"])

    def test_fano_orbit_partition(self):
        self.assertEqual(m.audit()["Fano_point_orbit_sizes"], (1, 3, 3))

    def test_intertwiner_basis_ranks(self):
        result = m.audit()
        self.assertEqual(result["forward_basis_ranks"], (1, 1, 1))
        self.assertEqual(result["reverse_basis_ranks"], (1, 1, 1))


if __name__ == "__main__":
    unittest.main()
