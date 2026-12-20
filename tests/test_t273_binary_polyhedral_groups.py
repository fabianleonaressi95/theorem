import unittest

from scripts.audits.t273_binary_polyhedral_groups import audit


class T273BinaryPolyhedralTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_BINARY_POLYHEDRAL_AUDIT")

    def test_group_counts_closure(self):
        self.assertEqual(self.result["counts"], {"2T": 24, "2O": 48, "2I": 120})
        self.assertTrue(all(self.result["closure"].values()))

    def test_double_cover(self):
        self.assertTrue(self.result["checks"]["cover_err"])

    def test_quotient_image_sizes(self):
        self.assertEqual(self.result["so3_image_sizes"], {"2T": 12, "2O": 24, "2I": 60})

    def test_quotient_order_histograms(self):
        # element counts by projective order; each {q,-q} class counted twice
        a5 = self.result["projective_order_histograms"]["2I_quotient_A5"]
        halved = {k: v // 2 for k, v in a5.items()}
        self.assertEqual(halved, {1: 1, 2: 15, 3: 20, 5: 24})
        s4 = self.result["projective_order_histograms"]["2O_quotient_S4"]
        self.assertEqual({k: v // 2 for k, v in s4.items()}, {1: 1, 2: 9, 3: 8, 4: 6})
        a4 = self.result["projective_order_histograms"]["2T_quotient_A4"]
        self.assertEqual({k: v // 2 for k, v in a4.items()}, {1: 1, 2: 3, 3: 8})

    def test_600cell(self):
        c = self.result["six_hundred_cell"]
        self.assertEqual(c["vertices"], 120)
        self.assertTrue(c["antipodal_pairing"])
        self.assertAlmostEqual(c["norms_min"], 1.0, places=9)
        self.assertAlmostEqual(c["norms_max"], 1.0, places=9)

    def test_subgroup_bridge(self):
        self.assertTrue(self.result["subgroup_bridge"]["2T_subset_2I"])
        self.assertFalse(self.result["subgroup_bridge"]["2O_subset_2I"])

    def test_pentagonal_bridge(self):
        p = self.result["pentagonal_bridge"]
        self.assertEqual(p["order_10_elements_in_2I"], 24)
        self.assertEqual(p["projective_order_5_elements_in_A5"], 48)


if __name__ == "__main__":
    unittest.main()
