import unittest

from scripts.audit_geom_bb_30_torsion_doublet_descent import audit


class GeomBB30TorsionDoubletDescentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_torsion_doublet_has_order_four_action(self):
        self.assertEqual(self.result["A_square"], "-I2")
        self.assertEqual(self.result["degree_three_central_sign"], -1)

    def test_no_nonzero_ordinary_equivariant_section(self):
        o = self.result["ordinary_section_obstruction"]
        self.assertEqual(o["kernel_dimension"], 0)
        self.assertFalse(o["nonzero_section_possible"])

    def test_auxiliary_plane_cancels_central_character(self):
        self.assertEqual(self.result["B_square"], "-I2")
        self.assertEqual(self.result["combined_tensor_action"]["G_square"], "I4")

    def test_nonzero_invariant_tensor_exists(self):
        c = self.result["combined_tensor_action"]
        self.assertTrue(c["v_plus_fixed"])
        self.assertEqual(c["plus_eigenspace_dimension"], 2)

    def test_full_rank_four_split(self):
        c = self.result["combined_tensor_action"]
        self.assertEqual(c["plus_eigenspace_dimension"], 2)
        self.assertEqual(c["minus_eigenspace_dimension"], 2)


if __name__ == "__main__":
    unittest.main()
