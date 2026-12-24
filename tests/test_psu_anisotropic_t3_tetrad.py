import unittest

from scripts.audit_psu_anisotropic_t3_tetrad import audit, build_components


class PSUAnisotropicT3TetradTests(unittest.TestCase):
    def test_exact_connection_torsion_and_flatness(self):
        result = audit()
        self.assertEqual(result["dimension"], 5)
        self.assertEqual(result["connection_components"], 4)
        self.assertEqual(result["torsion_components_including_antisymmetric_partners"], 8)
        self.assertEqual(result["curvature_components_nonzero"], 0)

    def test_component_builder(self):
        _, _, _, gamma, torsion, curvature = build_components()
        self.assertIn((0, 0, 1), gamma)
        self.assertIn((2, 1, 2), torsion)
        self.assertIn((2, 2, 1), torsion)
        self.assertEqual(curvature, {})


if __name__ == "__main__":
    unittest.main()
