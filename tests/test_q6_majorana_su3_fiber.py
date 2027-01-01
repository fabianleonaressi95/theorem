import unittest
from scripts.audit_q6_majorana_su3_fiber import audit_su3_fiber


class TestQ6MajoranaSU3LogicalFiber(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_su3_fiber()

    def test_exact_su3_representation_and_parity(self):
        r = self.result
        self.assertLess(r["majorana_clifford_error"], 1e-12)
        self.assertLess(r["fermion_CAR_error"], 1e-12)
        self.assertLess(r["su3_lie_algebra_error"], 1e-12)
        self.assertTrue(r["su3_preserves_total_fermion_parity"])
        self.assertTrue(r["su3_preserves_total_number"])
        self.assertEqual(r["fixed_parity_dimension_ranks"],
                         {"P_f_plus": 4, "N1": 3, "N3": 1})

    def test_su2_doublet_is_the_existing_q6_logical_fiber(self):
        r = self.result["SU2_23"]
        self.assertLess(r["lie_algebra_error"], 1e-12)
        self.assertLess(r["doublet_Pauli_intertwiner_error"], 1e-12)
        self.assertIn("defining doublet", r["x4=0_action"])

    def test_other_fiber_is_two_singlets_not_a_doublet(self):
        r = self.result["SU2_23"]
        self.assertLess(r["singlet_action_error"], 1e-12)
        self.assertIn("two SU(2) singlets", r["x4=1_action"])

    def test_full_su3_mixes_q6_fibers_but_su2_preserves_them(self):
        r = self.result["full_SU3_vs_Q6_fibers"]
        self.assertTrue(r["preserves_total_parity"])
        self.assertFalse(r["preserves_each_x4_fiber"])
        self.assertGreater(r["x4_mixing_witness"], 1e-12)
        self.assertTrue(r["SU2_23_preserves_x4_fiber"])

    def test_q6_spectator_sector_labels_are_preserved(self):
        self.assertLess(self.result["spectator_sector_labels_commutator_error"],
                        1e-12)


if __name__ == "__main__":
    unittest.main()
