import unittest

from scripts.audit_psu_frolov_weitzenboeck import audit


class PSUFrolovWeitzenboeckTests(unittest.TestCase):
    def test_exact_radial_tetrad_and_torsion(self):
        result = audit()
        self.assertEqual(result["connection_nonzero"],
                         {"Gamma^t_(t l)": "N'(l)/N(l)"})
        self.assertEqual(result["torsion_nonzero"],
                         {"T^t_(l t)": "N'(l)/N(l)"})
        self.assertEqual(result["weizenboeck_curvature_components_nonzero"], 0)

    def test_preserved_toroidal_triplet(self):
        result = audit()
        self.assertEqual(result["triplet_identity"], "A1-A2-A3=0")
        self.assertEqual(result["triplet_ratio_at_R_over_r_half"], "3:2:1")


if __name__ == "__main__":
    unittest.main()
