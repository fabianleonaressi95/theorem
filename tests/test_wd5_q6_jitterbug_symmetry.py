import unittest
from audits.audit_wd5_q6_jitterbug_symmetry import audit

class WeylQ6JitterbugBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_exact_weyl_orders_and_geometric_embedding(self):
        r=self.r
        self.assertEqual(r["weyl_D5_order"],1920)
        self.assertEqual(r["factorization"],"2^4 * 5! = 16 * 120 = 1920")
        self.assertEqual(r["standard_WD3_order"],24)
        self.assertEqual(r["geometric_octahedral_group_order"],24)
        self.assertTrue(r["geometric_O3_isomorphic_to_WD3"])
        self.assertTrue(r["geometric_O3_embeds_in_WD5_with_even_sign_parity"])
        self.assertEqual(r["Gray_T_order"],12)
        self.assertTrue(r["Gray_T_is_subgroup_of_geometric_O3"])
    def test_q6_projection_and_cuboctahedron_orbits(self):
        r=self.r
        self.assertEqual(r["Q6_WD5_orbit_sizes"],[16,16,16,16])
        self.assertEqual(r["Q3_geometric_O3_orbit_sizes"],[8])
        self.assertTrue(r["cuboctahedron_is_edge_midpoint_set_of_Q3"])
        self.assertEqual(r["cuboctahedron_geometric_O3_orbit_sizes"],[12])
        self.assertEqual(r["cuboctahedron_Gray_T_orbit_sizes"],[12])
        self.assertTrue(r["Q6_to_Q3_projection_geometric_O3_equivariant"])
    def test_actual_fcc_graph_and_gray_constraint_symmetry(self):
        r=self.r
        self.assertTrue(r["64TG_FCC_vertex_set_geometric_O3_invariant"])
        self.assertTrue(r["64TG_FCC_240_edge_graph_geometric_O3_invariant"])
        self.assertTrue(r["Gray_edge_orbit_partition_geometric_O3_invariant"])
        # The naive linear action on the orbit representative w is not yet the induced action/cocycle.
        self.assertFalse(r["Gray_two_edge_orbit_constraint_pair_geometric_O3_invariant"])
if __name__=="__main__": unittest.main()
