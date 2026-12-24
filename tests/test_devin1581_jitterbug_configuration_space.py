import unittest

from scripts.audits.devin1581_jitterbug_configuration_space import audit


class JitterbugConfigurationSpaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_certificate_status_and_model_size(self):
        self.assertEqual(self.result["status"], "NUMERIC_CONFIGURATION_SPACE_CERTIFICATE")
        space = self.result["configuration_space"]
        self.assertEqual(space["ambient_twist_dimension"], 120)
        self.assertEqual(space["revolute_joints"], 24)
        self.assertEqual(space["scalar_constraints"], 120)

    def test_one_internal_dof_on_both_branches(self):
        cert = self.result["certificate"]
        for key in ("M_O_samples", "M_T_samples", "M_T_endpoint_approach_samples"):
            samples = cert[key]
            self.assertTrue(samples)
            for sample in samples:
                self.assertEqual(sample["full_nullity"], 7)
                self.assertEqual(sample["global_SE3_rank"], 6)
                self.assertEqual(sample["internal_nullity_after_SE3_quotient"], 1)
                self.assertTrue(sample["one_internal_dof"])

    def test_mt_endpoint_gap_closes(self):
        gaps = self.result["certificate"]["M_T_endpoint_singular_gap"]
        self.assertEqual(len(gaps), 3)
        self.assertGreater(gaps[0], gaps[1])
        self.assertGreater(gaps[1], gaps[2])
        self.assertGreater(gaps[2], 0)

    def test_epistemic_limits_are_explicit(self):
        status = self.result["epistemic_status"]
        self.assertIn("NUMERIC", status)
        self.assertIn("OPEN", status)
        self.assertIn("global finite continuation", self.result["what_is_not_proved"][0])


if __name__ == "__main__":
    unittest.main()
