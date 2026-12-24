import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts", "audits"))
from t326_elliptic_torus_bridge import audit


class T326EllipticTorusBridgeTests(unittest.TestCase):
    def test_toroidal_surface(self):
        data = audit()["toroidal_surface"]
        self.assertEqual((data["vertices"], data["edges"], data["triangles"]), (12, 36, 24))
        self.assertEqual(data["euler_characteristic"], 0)
        self.assertTrue(data["coherent_orientation"])
        self.assertEqual(data["induced_C4_edges"], 4)

    def test_newton_polygon_and_elliptic_genus(self):
        data = audit()
        self.assertEqual(data["newton_polygon"]["interior_lattice_points"], 1)
        self.assertEqual(data["newton_polygon"]["boundary_lattice_points"], 9)
        self.assertEqual(data["fermat_cubic"]["genus"], 1)
        self.assertEqual(data["fermat_cubic"]["boundary_points"], 9)

    def test_no_direct_graded_identification(self):
        data = audit()["comparison"]
        self.assertEqual(data["adiprasito_B1_B2_dimensions_from_existing_exact_audits"], [9, 9])
        self.assertEqual(data["giesler_RInt1_RInt2_dimensions_from_weight_one_Hodge"], [1, 1])
        self.assertFalse(data["direct_degreewise_isomorphism"])


if __name__ == "__main__":
    unittest.main()
