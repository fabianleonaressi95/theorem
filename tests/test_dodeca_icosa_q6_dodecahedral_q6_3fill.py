import unittest

from audits.dodeca_icosa_q6_dodecahedral_q6_3fill import run_audit


class TestDodecahedralQ6ThreeFill(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_exact_equivariant_chain_map_through_dodecahedron_faces(self):
        r = self.result
        self.assertTrue(r["checks"]["dodecahedron_to_q6_2_boundary_exact"])
        self.assertTrue(r["checks"]["antipodal_equivariance_exact"])
        self.assertTrue(r["checks"]["dodecahedral_fundamental_cycle_closed"])
        self.assertTrue(r["checks"]["antipode_reverses_dodecahedron_orientation"])

    def test_selected_equivariant_extension_annihilates_fundamental_cycle(self):
        r = self.result
        self.assertFalse(r["image_cycle_nonzero"])
        self.assertEqual(r["image_cycle_support"], 0)
        self.assertTrue(r["checks"]["q6_image_is_2_cycle"])
        self.assertTrue(r["checks"]["q6_d2_d3_zero_exact"])
        # The corrected map is tested separately below; its nonzero image
        # is deliberately filled by a Q6 3-chain.

    def test_nonzero_antipodal_orientation_transport_to_q6_2_skeleton(self):
        r = self.result
        for key in (
            "chosen_3chain_is_antipodally_odd",
            "chosen_2cycle_is_antipodally_odd",
            "corrected_chain_map_boundary_exact",
            "corrected_chain_map_antipodal_equivariance",
            "corrected_fundamental_cycle_maps_to_q",
            "corrected_image_is_nonzero",
            "corrected_image_is_2_cycle",
        ):
            self.assertTrue(r["checks"][key], key)
        self.assertGreater(r["corrected_image_cycle_support"], 0)
        self.assertGreater(r["q6_three_chain_filler_support"], 0)

    def test_local_all_axis_cycle_is_antipodal_closed_and_nonzero(self):
        r = self.result
        for key in (
            "local_all_axis_chain_is_antipodally_odd",
            "local_all_axis_cycle_is_antipodally_odd",
            "local_all_axis_cycle_is_closed",
            "local_all_axis_cycle_is_nonzero",
        ):
            self.assertTrue(r["checks"][key], key)
        self.assertGreater(r["local_q6_2cycle_support"], 0)
        self.assertGreater(r["local_q6_3chain_support"], 0)

    def test_exact_icosahedral_a5_reynolds_cycle(self):
        r = self.result
        for key in (
            "a5_signed_action_commutes_with_cubical_boundary",
            "a5_vertex_orbit_is_full_and_stable",
            "a5_vertex_lift_all_elements_equivariant",
            "a5_icosahedral_graph_equals_hamming_two_graph",
            "a5_C0_vertex_map_equivariant",
            "a5_C1_edge_map_equivariant",
            "a5_source_fundamental_cycle_invariant",
            "a5_C2_face_map_equivariant",
            "corrected_chain_map_a5_equivariant",
            "a5_reynolds_cycle_is_invariant",
            "a5_reynolds_3chain_is_invariant",
            "a5_reynolds_cycle_is_antipodally_odd",
            "a5_reynolds_3chain_is_antipodally_odd",
            "a5_reynolds_cycle_is_closed",
            "a5_reynolds_cycle_is_nonzero",
        ):
            self.assertTrue(r["checks"][key], key)
        self.assertEqual(r["a5_signed_axis_group_order"], 60)
        self.assertEqual(r["a5_t146_vertex_code_stabilizer_order"], 1)
        self.assertEqual(r["a5_equivariant_vertex_orbit_stabilizer_order"], 60)
        self.assertGreater(r["a5_reynolds_q6_2cycle_support"], 0)
        self.assertGreater(r["a5_reynolds_q6_3chain_support"], 0)

    def test_all_residuals_are_exactly_zero(self):
        self.assertTrue(all(v == "0" for v in self.result["exact_residuals"].values()))


if __name__ == "__main__":
    unittest.main()
