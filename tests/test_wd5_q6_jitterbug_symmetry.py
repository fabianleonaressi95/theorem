import unittest
from audits.audit_wd5_q6_jitterbug_symmetry import audit

class WeylQ6JitterbugBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.report=audit()
    def test_exact_weyl_group_orders_and_subgroup(self):
        r=self.report
        self.assertEqual(r["weyl_D5_order"],1920)
        self.assertEqual(r["factorization"],"2^4 * 5! = 16 * 120 = 1920")
        self.assertEqual(r["weyl_D3_order"],24)
        self.assertEqual(r["tetrahedral_rotation_subgroup_order"],12)
        self.assertTrue(r["Gray_T_equals_det_plus_WD3"])
    def test_q6_orbits_and_q3_cuboctahedron_bridge(self):
        r=self.report
        self.assertEqual(r["Q6_WD5_orbit_sizes"],[16,16,16,16])
        self.assertEqual(r["Q3_WD3_orbit_sizes"],[4,4])
        self.assertTrue(r["cuboctahedron_is_edge_midpoint_set_of_Q3"])
        self.assertEqual(r["cuboctahedron_WD3_orbit_sizes"],[12])
        self.assertEqual(r["cuboctahedron_Gray_T_orbit_sizes"],[12])
        self.assertTrue(r["Q6_to_Q3_projection_WD3_equivariant"])
    def test_fcc_graph_and_gray_constraint_symmetry(self):
        r=self.report
        self.assertTrue(r["64TG_FCC_vertex_set_WD3_invariant"])
        self.assertTrue(r["64TG_FCC_240_edge_graph_WD3_invariant"])
        self.assertTrue(r["Gray_two_edge_orbit_constraint_pair_WD3_invariant"])
if __name__=="__main__": unittest.main()
