import unittest
from audits.t283_h3_q6_fourier_block_traces import audit

class T283Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=audit()

    def test_ten_conjugacy_classes(self):
        self.assertEqual(len(self.r["classes"]),10)
        self.assertEqual(sorted(x["size"] for x in self.r["classes"]),
                         [1,1,12,12,12,12,15,15,20,20])

    def test_ten_irreducible_character_traces(self):
        blocks=self.r["irreducible_fourier_trace_blocks"]
        self.assertEqual(len(blocks),10)
        self.assertEqual({x["degree"] for x in blocks},{1,3,4,5})

    def test_degree_three_galois_pair_and_sign_sectors(self):
        blocks=self.r["irreducible_fourier_trace_blocks"]
        three=[x for x in blocks if x["degree"]==3]
        self.assertEqual(len(three),4)
        self.assertEqual({x["C2_sign"] for x in three},{"+","-"})

    def test_exact_outputs(self):
        for block in self.r["irreducible_fourier_trace_blocks"]:
            self.assertIn("rational",block["trace_rho_A"])
            self.assertIn("sqrt5",block["central_projection_scalar"])

if __name__=="__main__":
    unittest.main()
