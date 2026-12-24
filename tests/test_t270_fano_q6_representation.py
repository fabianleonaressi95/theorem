import unittest

from scripts.audits.t270_fano_q6_representation import audit


class T270FanoQ6RepresentationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_FANO_Q6_REPRESENTATION_BRIDGE")

    def test_weight_space_decomposition(self):
        w = self.result["a5_on_q6_weight_spaces"]
        self.assertEqual(set(w), {f"Lambda^{k}" for k in range(7)})
        self.assertTrue(all(d["integrality_ok"] for d in w.values()))
        # sanity: Lambda^1 = permutation rep = 1 + 5
        self.assertEqual(w["Lambda^1"]["mult_trivial"], 1.0)
        self.assertEqual(w["Lambda^1"]["mult_5dim"], 1.0)
        self.assertEqual(w["Lambda^1"]["dim"], 6)
        self.assertEqual(w["Lambda^0"]["mult_trivial"], 1.0)
        # total dimension check
        for k, d in w.items():
            tot = (d["mult_trivial"] + 4 * d["mult_4dim"] + 5 * d["mult_5dim"]
                   + 6 * d["mult_3plus3bar"])
            self.assertAlmostEqual(tot, d["dim"], places=6)

    def test_a4_restrictions_integer(self):
        r = self.result["a4_restrictions"]
        for key in ("c60_60dim", "heawood_14dim", "q6_64dim"):
            m = r[key]["multiplicities"]
            for v in m.values():
                self.assertAlmostEqual(v, round(v), places=9)
        self.assertEqual(r["c60_60dim"]["multiplicities"]["3dim"], 15.0)
        self.assertEqual(r["heawood_14dim"]["multiplicities"]["3dim"], 2.0)
        self.assertEqual(r["q6_64dim"]["multiplicities"]["3dim"], 12.0)

    def test_common_constituents(self):
        c = self.result["common_constituents_via_A4"]
        self.assertTrue(c["trivial_1dim_present_in_all"])
        self.assertEqual(set(c["3dim_multiplicities"]), {"c60", "heawood", "q6"})

    def test_no_a5_psl27_identification(self):
        self.assertTrue(self.result["fano_psl27_side"]["a5_not_identified_with_psl27"])
        self.assertEqual(self.result["epistemic_status"]["full_psl27_decomposition"], "OPEN")

    def test_epistemic(self):
        ep = self.result["epistemic_status"]
        self.assertTrue(ep["weight_space_decomposition"].startswith("EXACT"))
        self.assertTrue(ep["a4_restriction_multiplicities"].startswith("EXACT"))
        self.assertEqual(ep["full_psl27_decomposition"], "OPEN")


if __name__ == "__main__":
    unittest.main()
