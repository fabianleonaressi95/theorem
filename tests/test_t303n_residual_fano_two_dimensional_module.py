import unittest
from scripts.audit_t303n_residual_fano_two_dimensional_module import audit

class T303nResidualFanoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_residual_projection(self):
        r = self.report["residual_projection"]
        self.assertEqual(r["rank"], 3)
        self.assertTrue(r["idempotent"])
        self.assertTrue(r["orthogonal_to_centered_panel_image"])

    def test_fixed_line_and_two_dimensional_irrep(self):
        f = self.report["fixed_line"]
        self.assertEqual(f["vector"], [-3, -3, 4, -3, 4, 4, -3])
        d = self.report["two_dimensional_component"]
        self.assertEqual(d["rank"], 2)
        self.assertEqual(d["character_by_S4_class"],
                         {"1111": "2", "112": "0", "22": "2", "13": "-1", "4": "0"})

    def test_exact_group_invariance(self):
        self.assertEqual(self.report["exact_checks"]["S4_elements"], 24)
        self.assertEqual(self.report["exact_checks"]["projector_invariance_checks"], 24)

if __name__ == "__main__":
    unittest.main()
