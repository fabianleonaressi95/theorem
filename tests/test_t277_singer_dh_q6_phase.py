import unittest
import numpy as np
from scripts.audits.t277_singer_dh_q6_phase import audit

class TestT277(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.d=audit()
    def test_pass(self): self.assertEqual(self.d["status"],"PASS_T277_SINGER_DH_Q6_PHASE")
    def test_fano(self): self.assertTrue(self.d["checks"]["fano_steiner_plane"])
    def test_generator(self):
        c=self.d["checks"]
        self.assertTrue(c["C_skew_symmetric"])
        self.assertTrue(c["C_commutes_with_Fano_incidence"])
        self.assertTrue(c["Cayley_phase_orthogonal"])
    def test_q6_extension(self):
        c=self.d["checks"]
        self.assertTrue(c["Q6_extension_orthogonal"])
        self.assertTrue(c["Q6_mixed_phase_commutes_with_both_Fano_factors"])
        q=self.d["q6_extension"]
        self.assertEqual((q["boundary"],q["mixed"]),(15,49))
    def test_obstructions_reported(self):
        q=self.d["q6_extension"]
        self.assertGreater(q["commutator_hamming_laplacian"],1e-6)
        self.assertGreater(q["commutator_global_complement"],1e-6)
    def test_not_alpha_em(self): self.assertTrue(self.d["period7"]["not_alpha_em"])

if __name__=="__main__": unittest.main()
