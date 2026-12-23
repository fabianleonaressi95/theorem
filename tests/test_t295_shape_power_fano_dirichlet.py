import unittest

from audits.t295_shape_power_fano_dirichlet import (
    audit,
    convergence_operator_audit,
    diagonal_gl3_orbits,
    fano_incidence,
    gl3_2_elements,
    matmul,
    q6_edges,
    q6_states,
    swap_module_audit,
    wedge_dirichlet_energy,
)


class T295ShapePowerAuditTests(unittest.TestCase):
    def test_fano_incidence_and_gram_identity(self):
        n = fano_incidence()
        self.assertEqual([sum(row) for row in n], [3] * 7)
        nt = [list(col) for col in zip(*n)]
        self.assertEqual([sum(nt[i]) for i in range(7)], [3] * 7)
        self.assertEqual(matmul(n, nt), [[1 + 2 * int(i == j) for j in range(7)] for i in range(7)])

    def test_heawood_counts(self):
        n = fano_incidence()
        self.assertEqual(len(n) * 2, 14)
        self.assertEqual(sum(map(sum, n)), 21)

    def test_q6_cube_counts_and_partition(self):
        states = q6_states()
        self.assertEqual(len(states), 64)
        self.assertEqual(len(q6_edges(states)), 192)
        sizes = [
            sum(1 for a, b in states if a == 0 and b == 0),
            sum(1 for a, b in states if a != 0 and b == 0),
            sum(1 for a, b in states if a == 0 and b != 0),
            sum(1 for a, b in states if a != 0 and b != 0),
        ]
        self.assertEqual(sizes, [1, 7, 7, 49])

    def test_wedge_energy_angle_scaling(self):
        e1 = wedge_dirichlet_energy(2.0, 3.0, 0.5, 0.1, 1.0)
        e2 = wedge_dirichlet_energy(2.0, 3.0, 1.0, 0.1, 1.0)
        self.assertAlmostEqual(e1, 2.0 * e2)
        self.assertGreater(e1, 0.0)

    def test_wedge_domain_validation(self):
        with self.assertRaises(ValueError):
            wedge_dirichlet_energy(1.0, 1.0, 0.0, 0.1, 1.0)
        with self.assertRaises(ValueError):
            wedge_dirichlet_energy(1.0, 1.0, 1.0, 1.0, 0.5)

    def test_fano_q6_coupling_respects_exchange_symmetry(self):
        result = convergence_operator_audit()
        self.assertEqual(result["overlay_edges"], 21)
        self.assertEqual(result["trace_L_Q6"], 384.0)
        self.assertEqual(result["trace_L_Fano_overlay"], 42.0)
        self.assertTrue(result["Q6_laplacian_swap_invariant"])
        self.assertTrue(result["Fano_overlay_swap_invariant"])
        self.assertTrue(result["combined_operator_swap_invariant"])

    def test_gl3_2_and_diagonal_orbits(self):
        self.assertEqual(len(gl3_2_elements()), 168)
        self.assertEqual(
            sorted(len(orbit) for orbit in diagonal_gl3_orbits(q6_states())),
            [1, 7, 7, 7, 42],
        )

    def test_swap_module_characteristic_zero_and_two(self):
        result = swap_module_audit()
        self.assertEqual(result["swap_on_64_states"]["fixed_basis_states"], 8)
        self.assertEqual(result["swap_on_64_states"]["transposition_pairs"], 28)
        self.assertEqual(result["swap_on_64_states"]["characteristic_zero_plus_dimension"], 36)
        self.assertEqual(result["swap_on_64_states"]["characteristic_zero_minus_dimension"], 28)
        self.assertEqual(result["swap_on_64_states"]["characteristic_two_kernel_dimension"], 36)
        self.assertEqual(result["swap_on_64_states"]["characteristic_two_image_dimension"], 28)
        self.assertEqual(result["swap_on_diagonal_orbits"]["invariants_in_plus_module"], 4)
        self.assertEqual(result["swap_on_diagonal_orbits"]["invariants_in_minus_module"], 1)
        self.assertEqual(result["product_group_orbits"]["sizes"], [1, 7, 7, 49])
        fano = result["fano_compatible_contragredient_action"]
        self.assertEqual(fano["orbit_sizes"], [1, 7, 7, 21, 28])
        self.assertTrue(fano["dot_product_incidence_preserved"])
        self.assertEqual(fano["fixed_subgroup_order"], 6)
        self.assertFalse(result["relation_to_existing_GAP_module"]["same_36_as_characteristic_zero_swap_plus"])

    def test_integrated_audit_epistemic_labels(self):
        result = audit()
        self.assertTrue(result["fano"]["NNt_equals_2I_plus_J"])
        self.assertEqual(result["swap_representation"]["GL3_2_order"], 168)
        self.assertIn("any ether/vortex interpretation", result["epistemic_status"]["OPEN"])
        self.assertIn("a Cartan Lie-algebra interpretation for the finite GL(3,2) action",
                      result["epistemic_status"]["OPEN"])


if __name__ == "__main__":
    unittest.main()


class T295FullerQ6Tests(unittest.TestCase):
    def test_exact_gram_rank_obstruction(self):
        from audits.t295_fuller_q6_synergetics import fuller_q6_audit
        result = fuller_q6_audit()
        self.assertEqual(result["ivm_candidate"]["gram_rank_over_Q"], 3)
        self.assertEqual(result["q6_coordinate_axes"]["gram_rank_over_Q"], 6)
        self.assertFalse(result["comparison"]["gram_preserving_linear_identification_exists"])

    def test_fuller_research_map_keeps_open_claims_open(self):
        from audits.t295_fuller_q6_synergetics import fuller_q6_audit
        result = fuller_q6_audit()
        self.assertEqual(
            result["research_map"]["tensegrity"]["status"],
            "OPEN; no geometry, constitutive law, or nonzero equilibrium stress fixed",
        )
        self.assertIn("OPEN", result["research_map"]["jitterbug"]["status"])
        self.assertIn(
            "not treated as an established physical anti-entropy law",
            result["research_map"]["syntropy"]["status"],
        )


class T295JitterbugTests(unittest.TestCase):
    def test_constant_length_jitterbug_and_polyhedral_checkpoints(self):
        from audits.t295_fuller_q6_synergetics import jitterbug_audit
        result = jitterbug_audit(samples=41)
        self.assertEqual(result["framework_bars"]["count"], 24)
        self.assertLess(result["framework_bars"]["maximum_sampled_squared_length_error"], 1e-10)
        self.assertTrue(result["conclusion"]["icosahedron_checkpoint_has_30_unit_pairs"])
        self.assertEqual(result["phases"]["vector_equilibrium"]["geometric_vertices"], 12)
        self.assertEqual(result["phases"]["icosahedral"]["geometric_vertices"], 12)
        self.assertEqual(result["phases"]["octahedral"]["geometric_vertices"], 6)
        self.assertTrue(result["conclusion"]["octahedron_edges_are_doubled"])
        self.assertEqual(
            result["phases"]["octahedral"]["bar_pair_multiplicities"],
            [(2, 12)],
        )
        self.assertEqual(
            result["phases"]["icosahedral"]["all_pairs_at_unit_distance"],
            30,
        )
        self.assertEqual(
            result["phases"]["icosahedral"]["all_pairs_at_unit_distance_exact_Qsqrt5"],
            30,
        )

    def test_q6_lift_uses_distinct_square_diagonals_not_cube_edges(self):
        from audits.t295_fuller_q6_synergetics import q6_jitterbug_lift_audit
        result = q6_jitterbug_lift_audit()
        self.assertEqual(result["source_graph"]["vertices"], 12)
        self.assertEqual(result["source_graph"]["edges"], 24)
        self.assertEqual(result["source_graph"]["degree_set"], [4])
        self.assertTrue(result["q6_labeling"]["injective"])
        self.assertTrue(result["q6_labeling"]["all_even_parity"])
        self.assertEqual(result["q6_labeling"]["mapped_bar_count"], 24)
        self.assertEqual(result["q6_labeling"]["distinct_q6_square_faces"], 24)
        self.assertTrue(result["obstruction_and_resolution"]["direct_1_skeleton_embedding_impossible"])
        self.assertTrue(result["obstruction_and_resolution"]["2_skeleton_diagonal_embedding_exists"])


    def test_jitterbug_mirror_branches_do_not_extend_to_q6_automorphism(self):
        from audits.t295_fuller_q6_synergetics import jitterbug_mirror_q6_automorphism_audit
        result = jitterbug_mirror_q6_automorphism_audit()
        self.assertEqual(result["enumerated_signed_coordinate_permutations"], 48)
        self.assertEqual(result["mirror_branch_correspondences_found"], 24)
        self.assertEqual(result["mirror_correspondences_preserving_all_hamming_distances"], 0)
        self.assertGreater(result["hamming_mismatch_pairs_min"], 0)
        self.assertFalse(result["q6_extension_exists_within_signed_coordinate_symmetry_class"])


    def test_jitterbug_has_mirror_equivariant_q6_lift_preserving_fano(self):
        from audits.t295_fuller_q6_synergetics import jitterbug_equivariant_q6_lift_audit
        result = jitterbug_equivariant_q6_lift_audit()
        self.assertEqual(result["source"]["cuboctahedron_vertices"], 12)
        self.assertEqual(result["source"]["cuboctahedron_bars"], 24)
        self.assertTrue(result["source"]["isomorphic_to_line_graph_of_Q3"])
        self.assertTrue(result["q6_code"]["injective"])
        self.assertTrue(result["q6_code"]["all_even_parity"])
        self.assertTrue(result["q6_code"]["all_24_bars_are_square_diagonals"])
        self.assertEqual(result["q6_code"]["distinct_square_faces"], 24)
        self.assertTrue(result["mirror"]["framework_label_bijection"])
        self.assertTrue(result["mirror"]["cube_edge_equivariance"])
        self.assertTrue(result["mirror"]["q6_automorphism_bijective"])
        self.assertTrue(result["mirror"]["q6_equivariance_on_12_labels"])
        self.assertTrue(result["mirror"]["q6_action_is_involution"])
        self.assertEqual(result["fano_overlay"]["incidence_pairs"], 21)
        self.assertTrue(result["fano_overlay"]["dot_product_incidence_preserved"])
        self.assertTrue(result["fano_overlay"]["left_right_sectors_exchanged"])
        self.assertTrue(result["conclusion"]["mirror_exchange_realized_by_q6_automorphism"])
