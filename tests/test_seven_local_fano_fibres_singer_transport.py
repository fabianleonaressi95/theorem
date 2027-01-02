import unittest
from scripts.audits.seven_local_fano_fibres_singer_transport import audit


class TestSevenLocalFanoFibresSingerTransport(unittest.TestCase):
    def test_exact_fibre_transport(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["local_fibres"], 7)
        polar_symbol = result["direction_only_polar_symbol"]
        self.assertEqual(polar_symbol["image_rank"], 2)
        self.assertEqual(polar_symbol["kernel_dimension"], 12)
        self.assertEqual(
            polar_symbol["status"],
            "EXACT_OBSTRUCTION_TO_DIRECTION_ONLY_IDENTIFICATION"
        )
        exterior = result["naive_labelled_exterior_torsion_bridge"]
        self.assertEqual(exterior["formal_generators"], 16)
        self.assertEqual(exterior["exterior_image_rank"], 15)
        self.assertEqual(exterior["common_monomial"], "e012345")
        self.assertFalse(exterior["injective"])
        self.assertFalse(exterior["K_tau_preserves_candidate_image"])
        self.assertEqual(exterior["K_tau_leak_rank"], 13)
        self.assertEqual(exterior["K_tau_leak_nonzero_entries"], 14)
        self.assertEqual(
            exterior["status"],
            "EXACT_OBSTRUCTION_TO_NAIVE_16D_EXTERIOR_MONOMIAL_INTERTWINER"
        )
        torsion_bridge = result["exchange_odd_BBGN_torsion_Krylov_bridge_candidate"]
        self.assertEqual(torsion_bridge["offsets_used"], 8)
        self.assertEqual(torsion_bridge["seven_Fano_label_seed_closure_rank"], 14)
        self.assertEqual(torsion_bridge["rank_profile_with_eight_offsets"], [8, 16, 16, 16, 16, 16])
        self.assertEqual(torsion_bridge["K_tau_Krylov_closure_dimension"], 16)
        self.assertTrue(torsion_bridge["K_tau_invariant"])
        self.assertTrue(torsion_bridge["exterior_exchange_is_involution"])
        self.assertTrue(torsion_bridge["K_tau_anticommutes_with_exterior_exchange"])
        self.assertEqual(torsion_bridge["seed_exchange_parity"], "odd")
        self.assertEqual(torsion_bridge["closure_exchange_parity_dimensions"], {"even": 8, "odd": 8})
        self.assertEqual(
            torsion_bridge["status"],
            "EXACT_16D_TORSION_INVARIANT_CLOSURE_WITH_EIGHT_OFFSETS_NOT_YET_FANO_INTERTWINER"
        )
        bbgn_c7 = result["BBGN_K_tau_Singer_C7_action"]
        self.assertEqual(bbgn_c7["exact_order"], 7)
        self.assertTrue(bbgn_c7["nontrivial"])
        self.assertTrue(bbgn_c7["commutes_with_K_tau"])
        self.assertTrue(bbgn_c7["commutes_with_signed_exchange"])
        self.assertTrue(bbgn_c7["orthogonal_for_induced_exterior_metric"])
        self.assertTrue(bbgn_c7["regular_seven_label_module_up_to_Fourier_conjugacy"])
        self.assertFalse(bbgn_c7["raw_eight_offset_shift"])
        self.assertEqual(
            bbgn_c7["status"],
            "EXACT_C7_ACTION_COMMUTING_WITH_BBGN_TORSION_AND_EXCHANGE"
        )
        bbgn_hodge = result["BBGN_Hodge_exchange_model"]
        self.assertTrue(bbgn_hodge["commutes_with_K_tau"])
        self.assertTrue(bbgn_hodge["commutes_with_signed_exchange"])
        self.assertTrue(bbgn_hodge["self_adjoint_for_induced_exterior_metric"])
        self.assertTrue(bbgn_hodge["matches_cubical_Hodge_joint_spectrum"])
        self.assertEqual(bbgn_hodge["Singer_commutator_rank"], 8)
        self.assertEqual(bbgn_hodge["Singer_commutator_nonzero_entries"], 36)
        self.assertTrue(bbgn_hodge["isometry_to_cubical_Hodge_exchange_module_exists"])
        self.assertFalse(bbgn_hodge["isometry_is_canonical"])
        c7_hodge_obstruction = result["BBGN_C7_Hodge_dimension_obstruction"]
        self.assertEqual(c7_hodge_obstruction["nontrivial_real_C7_planes_per_exchange_parity"], 3)
        self.assertEqual(c7_hodge_obstruction["maximum_planes_fit_in_joint_Hodge_eigenspaces"], 2)
        self.assertFalse(c7_hodge_obstruction["simultaneous_C7_Hodge_exchange_intertwiner_exists"])
        self.assertEqual(c7_hodge_obstruction["status"], "EXACT_DIMENSION_OBSTRUCTION")
        fourier = result["polar_C7_real_Fourier_decomposition"]
        self.assertEqual(sum(fourier["dimensions"].values()), 7)
        self.assertEqual(fourier["projector_ranks_from_real_C7_representation"], [1, 2, 2, 2])
        self.assertTrue(fourier["canonical_on_oriented_seven_cycle"])
        self.assertFalse(fourier["transfers_to_Hodge_closure"])
        self.assertEqual(
            fourier["status"],
            "EXACT_LABEL_MODULE_DECOMPOSITION_NOT_HODGE_EQUIVARIANT"
        )
        self.assertTrue(result["singer_transport"]["seventh_power_identity"])
        self.assertEqual(result["singer_transport"]["T386_7_weighted_action"], "EXACT_CERTIFICATE")
        self.assertEqual(result["singer_transport"]["weighted_chain_intertwining_identities"], 2)
        self.assertTrue(result["singer_transport"]["weighted_B7_Q6_fibre_intertwining"])
        hodge = result["standard_Q6_cubical_Hodge"]
        self.assertFalse(hodge["fibre_module_Hodge_invariant"])
        self.assertEqual(hodge["Hodge_residual_rank"], 2)
        self.assertFalse(hodge["compressed_Hodge_commutes_with_Singer"])
        self.assertEqual(hodge["compressed_Hodge_commutator_rank"], 14)
        closure = result["Hodge_Krylov_closure"]
        self.assertEqual(closure["dimension"], 16)
        self.assertTrue(closure["stabilizes_after_first_Hodge_image"])
        self.assertTrue(closure["Hodge_invariant"])
        self.assertFalse(closure["Singer_extension_preserving_Delta2_relations"])
        self.assertGreater(closure["relation_space_rank_after_candidate_shift"], 16)
        self.assertEqual(closure["original_relation_space_rank"], 16)
        obstruction = result["simultaneous_C7_Hodge_exchange_obstruction"]
        self.assertEqual(obstruction["joint_Hodge_eigenspace_dimensions_per_exchange_parity"], [1, 3, 3, 1])
        self.assertEqual(obstruction["required_distinct_nontrivial_real_C7_planes_per_parity"], 3)
        self.assertEqual(obstruction["maximum_planes_that_fit_in_Hodge_eigenspaces"], 2)
        self.assertFalse(obstruction["exchange_commuting_C7_regular_label_embedding_exists"])
        self.assertEqual(obstruction["status"], "EXACT_DIMENSION_OBSTRUCTION")
        label_c7 = result["explicit_label_retaining_C7_on_Hodge_closure"]
        self.assertEqual(label_c7["parity_residual_dimensions"], {"exchange_even": 1, "exchange_odd": 1})
        self.assertTrue(label_c7["orthogonal_for_induced_Q6_metric"])
        self.assertEqual(label_c7["exact_order"], 7)
        self.assertTrue(label_c7["commutes_with_pole_exchange"])
        self.assertFalse(label_c7["commutes_with_standard_Delta2"])
        self.assertEqual(label_c7["status"], "EXACT_CONSTRUCTION_LABEL_RETAINING_NOT_HODGE_EQUIVARIANT")
        correction = result["Reynolds_correction_spectrum"]
        self.assertTrue(correction["indefinite"])
        self.assertEqual(correction["trace"], 0)
        self.assertGreater(correction["rank"], 0)
        self.assertIn("zero trace", correction["inertia_proof"])
        self.assertFalse(correction["can_equal_nonzero_scalar_times_TstarT"])
        self.assertEqual(correction["status"], "EXACT_OBSTRUCTION_TO_SCALAR_TORSION_SQUARE_IDENTIFICATION")
        averaged = result["Singer_Reynolds_Hodge_candidate"]
        self.assertTrue(averaged["self_adjoint_for_induced_metric"])
        self.assertTrue(averaged["positive_semidefinite"])
        self.assertTrue(averaged["commutes_with_C7"])
        self.assertTrue(averaged["commutes_with_pole_exchange"])
        self.assertTrue(averaged["differs_from_standard_Delta2"])
        self.assertFalse(averaged["identified_with_BBGN_torsion"])
        alternative = result["alternative_Hodge_exchange_compatible_C7"]
        self.assertTrue(alternative["orthogonal_order_seven_action_exists"])
        self.assertTrue(alternative["commutes_with_standard_Delta2"])
        self.assertTrue(alternative["commutes_with_block_exchange"])
        self.assertEqual(alternative["exact_order"], 7)
        self.assertFalse(alternative["canonical_plane_selection_from_Fano_data"])
        self.assertEqual(
            alternative["joint_eigenspace_dimensions_by_Delta2_eigenvalue"],
            {
                "6": {"exchange_even": 1, "exchange_odd": 1},
                "8": {"exchange_even": 3, "exchange_odd": 3},
                "10": {"exchange_even": 3, "exchange_odd": 3},
                "12": {"exchange_even": 1, "exchange_odd": 1},
            },
        )
        self.assertTrue(result["b7_q6_map"]["mod2_image_nonzero"])


if __name__ == "__main__":
    unittest.main()
