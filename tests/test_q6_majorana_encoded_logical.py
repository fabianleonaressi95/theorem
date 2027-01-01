import unittest
from scripts.audit_q6_majorana_encoded_logical import audit_encoded_logical

class TestQ6MajoranaEncodedLogical(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_encoded_logical()

    def test_six_majoranas_and_fixed_parity(self):
        r=self.result
        self.assertEqual(r["clifford_relations"],"PASS")
        self.assertLess(r["fermion_parity_identity_error"],1e-12)
        self.assertLess(r["four_majorana_block_parity_error"],1e-12)
        self.assertLess(r["majorana_hermiticity_error"],1e-12)
        self.assertLess(r["majorana_parity_anticommutator_error"],1e-12)
        self.assertEqual(r["fixed_parity_dimension"],32)

    def test_four_majorana_logical_qubit(self):
        r=self.result
        self.assertEqual(r["sector_count"],16)
        self.assertEqual(r["sector_dimension_distribution"],{"2":16})
        self.assertTrue(r["encoded_logical_pair"]["commutes_with_four_sector_observables_and_total_parity"])

    def test_six_majoranas_transport_to_css_paulis(self):
        r=self.result
        self.assertEqual(r["transported_majorana_count"],6)
        self.assertEqual(r["transported_majoranas_anticommute"],"PASS")
        self.assertEqual(r["all_majoranas_flip_total_parity"],"PASS")
        self.assertEqual(len(r["transported_majorana_words"]),6)

    def test_css_pauli_intertwiner(self):
        self.assertEqual(self.result["css_transport"]["logical_anticommutation"],"PASS")
        self.assertEqual(self.result["css_transport"]["both_logicals_commute_with_total_parity"],"PASS")

if __name__=="__main__": unittest.main()
