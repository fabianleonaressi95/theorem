import unittest
from fractions import Fraction
from scripts.audit_t301_snub_jessen_q6_atlas import audit, euler_characteristic

class T301SnubJessenQ6AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_all_registered_solid_f_vectors_are_spherical(self):
        for name, row in self.result["solid_counts"].items():
            self.assertEqual(row["euler"], 2, name)
        self.assertEqual(self.result["solid_counts"]["snub_cube"],
                         {"V": 24, "E": 60, "F": 38, "euler": 2})

    def test_jessen_direct_and_reflected_landmarks(self):
        j = self.result["jessen"]["landmarks"]
        self.assertEqual(j["t_1_3"]["orientation"], "direct")
        self.assertEqual(j["t_2_3"]["orientation"], "reflected")
        self.assertTrue(j["t_1_3"]["vertex_similarity"])
        self.assertTrue(j["t_2_3"]["vertex_similarity"])
        self.assertEqual(j["t_1_3"]["shape_ratio"], "2")
        self.assertEqual(j["t_2_3"]["shape_ratio"], "2")

    def test_stachel_trajectory_landmarks_are_unit_norm(self):
        j = self.result["jessen"]["landmarks"]
        self.assertEqual(j["t_1_3"]["a13_squared_norm"], "1")
        self.assertEqual(j["t_2_3"]["a13_squared_norm"], "1")
        self.assertEqual(j["t_1_3"]["tau"], ("1/2", "sqrt(3)/2", "pi/6"))
        self.assertEqual(j["t_2_3"]["tau"], ("1", "0", "pi/2"))

    def test_snub_patterns_remain_two_distinct_incidence_certificates(self):
        s = self.result["snub_cube"]
        self.assertEqual(s["pattern_count"], 2)
        self.assertEqual(s["chiral_incidence_patterns_from_T156"],
                         ["010101010101", "101010101010"])
        self.assertEqual(s["incidence_status"], "EXACT_CERTIFICATE_IN_T156")

    def test_q6_chirality_bridge_is_not_promoted(self):
        q6 = self.result["q6"]
        self.assertEqual(q6["state_count"], 64)
        self.assertEqual(q6["fano_partition"], "1 + 7_L + 7_R + 49")
        self.assertTrue(q6["left_right_exchange_is_an_abstract_involution"])
        self.assertEqual(q6["snub_chirality_realization_by_that_exchange"], "OPEN")

    def test_full_linkage_and_continuous_motion_remain_open(self):
        self.assertEqual(self.result["jessen"]["full_20_face_rigid_linkage_identity"], "OPEN")
        self.assertEqual(self.result["jessen"]["jessen_monodromy"], "OPEN")
        self.assertEqual(self.result["epistemic"]["PROVED"], [])

    def test_snub_twist_and_octagonal_half_step_are_distinct(self):
        a = self.result["angle_convention_audit"]
        self.assertAlmostEqual(a["tribonacci_root"], 1.839286755214161, places=14)
        self.assertAlmostEqual(a["standard_uniform_snub_twist_degrees"],
                               16.46756040038636, places=12)
        self.assertAlmostEqual(a["difference_degrees"],
                               6.03243959961364, places=12)
        self.assertAlmostEqual(a["tan_octagonal_half_step"],
                               2 ** 0.5 - 1, places=14)
        self.assertFalse(a["same_angle_under_same_convention"])
        self.assertEqual(a["22_5_degree_kinematic_role"],
                         "SOURCE_REPORTED_ROTATION_AXIS_AND_FRAME_UNSPECIFIED")
        self.assertEqual(a["octagonal_half_step_interpretation"],
                         "HYPOTHESIS_NOT_ESTABLISHED")
        self.assertAlmostEqual(a["forced_tribonacci_cubic_residual"],
                               2 + 2 * (2 ** 0.5), places=14)
        self.assertAlmostEqual(a["forced_tau_if_angles_equal"],
                               1 + 2 ** 0.5, places=14)
        self.assertEqual(a["jitterbug_ve_icosahedron_angle_degrees_reported_separately"],
                         22.23875609)

    def test_euler_helper(self):
        self.assertEqual(euler_characteristic((12, 30, 20)), 2)

if __name__ == "__main__":
    unittest.main()
