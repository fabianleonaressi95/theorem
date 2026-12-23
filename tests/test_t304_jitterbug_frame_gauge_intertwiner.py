import unittest
from scripts.audit_t304_jitterbug_frame_gauge_intertwiner import audit, gl32, H, mm, transpose

class T304FrameGaugeTests(unittest.TestCase):
    def test_gl32_order(self):
        self.assertEqual(len(gl32()),168)
    def test_complementary_half_turn_is_involution(self):
        self.assertEqual(mm(H,H),((1,0,0),(0,1,0),(0,0,1)))
    def test_half_turn_is_proper_rotation(self):
        self.assertEqual(H[0][0]*H[1][1]*H[2][2],1)
        self.assertEqual(sum(H[i][i] for i in range(3)),-1)
    def test_transpose_is_inverse(self):
        self.assertEqual(mm(H,transpose(H)),((1,0,0),(0,1,0),(0,0,1)))
    def test_audit_epistemic_boundary(self):
        result=audit()
        self.assertEqual(result["status"],"PASS")
        self.assertEqual(result["exact"]["pointwise_matching_stabilizer_order"],168)
        self.assertEqual(result["exact"]["product_order"],28224)
        self.assertEqual(result["epistemic"]["continuous_realization_by_Jitterbug_frame_field"],"OPEN")

if __name__=="__main__":
    unittest.main()
