import unittest
from scripts.audit_t303f_full_fano_channel_action import audit
class T303fTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.r=audit()
 def test_fano_and_line_orbit(self):
  e=self.r["exact"]; self.assertEqual((e["Fano_points"],e["Fano_lines"]),(7,7)); self.assertEqual(e["GL3_2_order"],168); self.assertEqual(e["number_of_distinguished_line_choices"],7); self.assertEqual(e["line_stabilizer_order"],24)
 def test_shared_cap(self): self.assertTrue(self.r["exact"]["normal_cap_shared_by_both_parity_sections"])
 def test_diagonal_constraint(self):
  e=self.r["exact"]; self.assertEqual(e["pairs_preserving_shared_channel_identification"],168); self.assertEqual(e["fixed_line_common_diagonal_S4_order"],24)
 def test_product_not_established(self):
  e=self.r["exact"]; self.assertEqual(e["independent_product_group_order"],28224); self.assertEqual(e["product_to_diagonal_index"],168); self.assertEqual(self.r["epistemic"]["full_independent_GL3_2_x_GL3_2_intertwiner"],"OPEN_NOT_ESTABLISHED")
if __name__=="__main__": unittest.main()
