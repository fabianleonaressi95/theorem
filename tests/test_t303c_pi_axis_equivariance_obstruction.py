import unittest

from scripts.audit_t303c_pi_axis_equivariance_obstruction import audit


class T303cPiAxisObstructionTests(unittest.TestCase):
    def test_exact_stabilizer_witness(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertTrue(all(report["checks"].values()))
        self.assertEqual(report["exact_witness"]["G_U_Gtranspose"],
                         report["exact_witness"]["half_turn_U"])

    def test_no_canonical_oriented_axis_from_rotation_alone(self):
        report = audit()
        self.assertEqual(
            report["epistemic"]["canonical_oriented_axis_from_rotation_alone"],
            "IMPOSSIBLE",
        )
        self.assertEqual(
            report["epistemic"]["canonical_unoriented_axis_line"], "EXACT"
        )

    def test_spin_sign_remains_open_without_extra_data(self):
        report = audit()
        self.assertEqual(
            report["epistemic"]["T303b_four_cycle_spin_signs"],
            "OPEN_UNTIL_EXTRA_ORIENTATION_DATA_IS_SPECIFIED",
        )


if __name__ == "__main__":
    unittest.main()
