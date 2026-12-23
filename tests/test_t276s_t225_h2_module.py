import unittest
from scripts.audits.t276s_t225_h2_module import (
    GENERATORS, build_cell_actions, build_kernel_basis, build_relative_boundaries,
    check_boundary_equivariance, check_group_relations, induce_h2_action,
)

class TestT276ST225H2Module(unittest.TestCase):
    def test_cellular_action_and_boundaries(self):
        v,e,s,d1,d2=build_relative_boundaries()
        actions=build_cell_actions(v,e,s)
        self.assertEqual((len(v),len(e),len(s)),(22,96,165))
        for name,(a0,a1,a2) in actions.items():
            with self.subTest(generator=name,degree=1):
                self.assertTrue(check_boundary_equivariance(d1,a1,a0))
            with self.subTest(generator=name,degree=2):
                self.assertTrue(check_boundary_equivariance(d2,a2,a1))

    def test_integral_kernel_and_group_relations(self):
        v,e,s,d1,d2=build_relative_boundaries()
        actions=build_cell_actions(v,e,s)
        z,free=build_kernel_basis(d2)
        self.assertEqual(len(free),91)
        h2={name:induce_h2_action(a[2],z,free) for name,a in actions.items()}
        self.assertEqual(set(h2),set(GENERATORS))
        self.assertTrue(check_group_relations(h2))

if __name__=="__main__": unittest.main()
