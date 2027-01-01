import unittest
from scripts.audit_geom_bb_25_binocular_tetrahedral_exchange import audit

class GeomBB25BinocularTetrahedralExchangeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=audit()
    def test_regular_tetrahedron(self):
        self.assertEqual(self.result["tetrahedron_vertex_squared_norms_unscaled"],[3]*4)
        self.assertEqual(self.result["six_pairwise_dot_products_unscaled"],[-1]*6)
    def test_eye_swap_is_proper_involution(self):
        self.assertEqual(self.result["determinant"],1)
        self.assertEqual(self.result["order"],2)
    def test_eye_swap_is_double_transposition(self):
        self.assertEqual(self.result["induced_permutation_one_based"],[3,4,1,2])
        self.assertEqual(self.result["cycle_type"],"(1 3)(2 4)")
        self.assertEqual(self.result["permutation_parity"],"even")

if __name__=="__main__": unittest.main()
