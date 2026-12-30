import unittest
from audit_24cell_fano_lucas_q6 import audit, hurwitz_units, gl32, fano_lines, lucas_period

class ExactAudit(unittest.TestCase):
    def test_hurwitz_vertex_count(self):
        self.assertEqual(len(hurwitz_units()), 24)

    def test_fano_automorphism_group_order(self):
        self.assertEqual(len(gl32()), 168)

    def test_fano_incidence_lines(self):
        self.assertEqual(len(fano_lines()), 7)

    def test_lucas_period(self):
        self.assertEqual(lucas_period()[0], 12)

    def test_combined_certificate(self):
        result = audit()
        self.assertEqual(result["Q6_product_group_order"], 28224)
        self.assertEqual(result["Q6_orbits"], [1,7,7,49])
        self.assertEqual(result["24cell_to_Q6_equivariant_map"], "OPEN")

if __name__ == "__main__":
    unittest.main()
