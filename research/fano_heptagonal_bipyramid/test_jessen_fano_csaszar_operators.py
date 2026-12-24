import unittest
import jessen_fano_csaszar_operators as m

class OperatorBridgeTests(unittest.TestCase):
    def test_eight_state_encoding_and_cyclic_operator(self):
        self.assertEqual(len(m.m8 if hasattr(m,"m8") else m.state_operator_permutations()[0]),8)
        self.assertEqual(m.POWERS,(1,2,4,3,6,7,5))
        self.assertTrue(all(m.state_M_n(x,7)==x for x in m.POWERS))
        self.assertEqual(len({m.state_M_n(1,k) for k in range(7)}),7)

    def test_zero_is_exceptional_fixed_state(self):
        self.assertEqual(m.state_M(0),0)
        self.assertEqual(m.state_S(0),0)
        self.assertEqual({m.state_M(x) for x in range(1,8)},set(range(1,8)))

    def test_coding_conjugates_state_operators(self):
        result=m.audit()
        self.assertTrue(result["coding_conjugates_M_to_R"])
        self.assertTrue(result["coding_conjugates_inversion_to_S"])

    def test_face_permutations_are_exact(self):
        result=m.audit()
        self.assertTrue(result["R_preserves_each_face_family"])
        self.assertTrue(result["S_exchanges_face_families"])
        self.assertEqual(len(set(result["R_face_permutation"])),14)
        self.assertEqual(len(set(result["S_face_permutation"])),14)

    def test_chain_maps_commute_with_boundary(self):
        result=m.audit()
        self.assertEqual(result["M_chain_map_degrees_1_2"],(True,True))
        self.assertEqual(result["S_chain_map_degrees_1_2"],(True,True))

    def test_reflection_is_not_linear(self):
        x,y=m.audit()["inversion_not_F2_linear_witness"]
        self.assertNotEqual(m.state_S(x^y),m.state_S(x)^m.state_S(y))

    def test_nonzero_translations_do_not_preserve_fano_points(self):
        for a in range(1,8):
            self.assertEqual(m.state_translation(a,a),0)
            self.assertNotIn(m.state_translation(a,a),m.POWERS)

    def test_no_equivariant_extension_including_zero(self):
        # A map intertwining M on V and R on seven vertices would send
        # M-fixed zero to an R-fixed vertex, but R has no fixed vertices.
        self.assertTrue(m.audit()["no_equivariant_extension_to_all_8_states"])

if __name__=="__main__": unittest.main()
