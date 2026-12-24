import unittest

from scripts.audit_psu_3p1_t2_tetrad import audit, build_components


class PSU3P1T2TetradTests(unittest.TestCase):
    def test_exact_four_dimensional_tetrad(self):
        result = audit()
        self.assertEqual(result["dimension"], 4)
        self.assertEqual(result["spatial_topology"], "T2")
        self.assertEqual(result["connection_components"], 3)
        self.assertEqual(result["torsion_components_including_partners"], 6)
        self.assertEqual(result["curvature_components_nonzero"], 0)

    def test_triplet_and_throat(self):
        result = audit()
        self.assertEqual(result["triplet_identity"], "a1-a2-a3=0")
        self.assertEqual(result["throat_rates"], "a1(0)=a2(0)=a3(0)=0")

    def test_full_component_builder(self):
        _, _, _, _, _, _, _, gamma, torsion, curvature = build_components()
        self.assertEqual(len(gamma), 3)
        self.assertEqual(len(torsion), 6)
        self.assertEqual(curvature, {})


if __name__ == "__main__":
    unittest.main()
