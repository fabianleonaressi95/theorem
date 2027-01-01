import unittest
from scripts.audit_q6_majorana_css_transport import audit_transport

class TestQ6MajoranaCssTransport(unittest.TestCase):
    def test_six_transported_majoranas_anticommute(self):
        r=audit_transport()
        self.assertEqual(r["pairwise_anticommutators"],"PASS: all 15 pairs anticommute")

    def test_majoranas_preserve_logical_qubit(self):
        self.assertEqual(audit_transport()["commutes_with_both_CSS_logicals"],"PASS")

    def test_fifteen_bivectors_preserve_fixed_parity(self):
        r=audit_transport()
        self.assertEqual(r["so6_bivector_count"],15)
        self.assertEqual(r["bivectors_commute_with_total_fermion_parity"],"PASS")

    def test_transport_is_explicit_pauli_data(self):
        r=audit_transport()
        self.assertEqual(len(r["transported_majoranas"]),6)
        for g in r["transported_majoranas"]:
            self.assertIn("physical_X_support",g)
            self.assertIn("physical_Z_support",g)

if __name__=="__main__": unittest.main()
