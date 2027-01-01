import unittest
from scripts.audit_geom_bb_34_fano_s4_orthogonal_projectors import run
class GeomBB34FanoS4ProjectorTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.data=run()
 def test_exact_orthogonal_isotypic_projectors(self):
  self.assertEqual(self.data["source_projector_ranks"],{"2":2,"3":3,"3p":3})
  self.assertTrue(self.data["projectors_are_GW_orthogonal"])
  self.assertTrue(self.data["sum_projectors_equals_P8"])
 def test_transfer_to_physical_bivectors(self):
  self.assertEqual(self.data["physical_bivector_image_ranks"],{"2":2,"3":3,"3p":3})
 def test_eye_swap_double_transposition_spectrum(self):
  self.assertEqual(self.data["eye_swap_eigenstructure"],{
   "2":{"dimension":2,"eigenvalue_plus_dimension":2,"eigenvalue_minus_dimension":0},
   "3":{"dimension":3,"eigenvalue_plus_dimension":1,"eigenvalue_minus_dimension":2},
   "3p":{"dimension":3,"eigenvalue_plus_dimension":1,"eigenvalue_minus_dimension":2}})
 def test_residual_plane_is_not_order_four_compensator(self):
  self.assertEqual(self.data["eye_swap_eigenstructure"]["2"]["eigenvalue_minus_dimension"],0)
if __name__=="__main__": unittest.main()
