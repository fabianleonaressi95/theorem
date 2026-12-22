import unittest
from scripts.audit_t303m_s4_fano_frame_intertwiner import audit

class T303mS4FanoFrameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_group_and_character_decomposition(self):
        d = self.report["character_decomposition"]
        self.assertEqual(self.report["group"]["order"], 24)
        self.assertEqual(d["centered_Fano_module_R7_zero_sum"]["standard_3"], 1)
        self.assertEqual(d["centered_Fano_module_R7_zero_sum"]["standard_2"], 1)
        self.assertEqual(d["centered_Fano_module_R7_zero_sum"]["trivial_1"], 1)
        self.assertEqual(d["determinant_twisted_panel_SO3_module"]["sign_twist_3"], 1)

    def test_exact_intertwiner(self):
        x = self.report["explicit_intertwiner"]
        self.assertEqual(x["matrix_A"], [
            [2, 2, -2], [2, -2, 2], [0, 0, 0], [-2, 2, 2],
            [0, 0, 0], [0, 0, 0], [-2, -2, -2]])
        self.assertEqual(x["gram_matrix"], [[16, 0, 0], [0, 16, 0], [0, 0, 16]])
        self.assertEqual(x["equivariance_checks"], 24)

    def test_no_proper_SO3_summand(self):
        d = self.report["character_decomposition"]["centered_Fano_module_R7_zero_sum"]
        self.assertEqual(d["sign_twist_3"], 0)

if __name__ == "__main__":
    unittest.main()
