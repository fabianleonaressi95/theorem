import math
import unittest

from scripts.audits.t266_c60_rotational_structure import audit


class T266C60RotationalStructureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_C60_ROTATIONAL_CERTIFICATES")

    def test_combinatorics(self):
        c = self.result["combinatorics"]
        self.assertEqual((c["vertices"], c["edges"], c["faces"]), (60, 90, 32))
        self.assertEqual(c["pentagons"], 12)
        self.assertEqual(c["hexagons"], 20)
        self.assertTrue(c["three_regular"])
        self.assertTrue(c["each_edge_two_faces"])
        self.assertEqual(c["euler"], 2)
        self.assertTrue(c["uniform_edge_lengths"])
        self.assertTrue(c["faces_planar"])
        self.assertTrue(c["faces_equiangular"])

    def test_symmetry_group(self):
        s = self.result["symmetry"]
        self.assertEqual(s["proper_rotation_group_I_order"], 60)
        self.assertTrue(s["group_closed_under_composition"])
        self.assertTrue(s["centrosymmetric"])
        self.assertEqual(s["full_group_Ih_order"], 120)
        orders = {t["order"]: t["axes"] for t in s["axis_table"]}
        self.assertEqual(orders, {5: 6, 3: 10, 2: 15})

    def test_orbits(self):
        o = self.result["orbits_under_I"]
        self.assertEqual(o["vertex_orbit_sizes"], [60])
        self.assertEqual(o["vertex_stabilizer_order"], 1)
        self.assertTrue(o["regular_action_on_vertices"])
        self.assertEqual(o["pentagon_orbit_sizes"], [12])

    def test_frank_charges(self):
        f = self.result["frank_charges"]
        self.assertEqual(f["vertex_figure"], "5.6.6")
        self.assertAlmostEqual(f["vertex_defect"], math.pi/15, places=12)
        self.assertAlmostEqual(f["pentagon_charge"], math.pi/3, places=12)
        self.assertTrue(f["gauss_bonnet_4pi"])
        self.assertAlmostEqual(f["total"], 4*math.pi, places=9)

    def test_direction_coincidences_and_open_items(self):
        j = self.result["jitterbug_links"]
        self.assertTrue(j["pentagon_centres_equal_icosa_vertex_directions"])
        self.assertTrue(j["hexagon_centres_equal_icosa_face_directions"])
        self.assertEqual(j["kinematic_jitterbug_map"], "OPEN")
        self.assertIn("REFUTED", self.result["mobius_chirality"]["c60_intrinsic_mobius_monodromy"])
        q = self.result["q6_connection"]
        self.assertTrue(q["vertices_form_regular_I_torsor"])
        self.assertEqual(q["canonical_map_c60_to_q6"].split(" ")[0], "OPEN")
        self.assertEqual(self.result["construction"]["alpha"], 1.0/3.0)


if __name__ == "__main__":
    unittest.main()
