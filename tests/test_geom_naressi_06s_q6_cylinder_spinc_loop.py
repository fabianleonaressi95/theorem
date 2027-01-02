import unittest
from scripts.audit_geom_naressi_06s_q6_cylinder_spinc_loop import (
    cycle, cycle_edges, reflect, p, q_of_vertex, a0, a2, defect0, defect2,
)

class Q6CylinderSpinCLoopTests(unittest.TestCase):
    def test_reflection_reverses_q6_cycle(self):
        self.assertTrue(all(reflect(cycle[i]) == cycle[(-i) % 6] for i in range(6)))

    def test_both_defect_representatives_have_same_wilson_sign(self):
        self.assertEqual(sum(e in a0 for e in cycle_edges) % 2, 1)
        self.assertEqual(sum(e in a2 for e in cycle_edges) % 2, 1)
        self.assertNotEqual(defect0, defect2)

    def test_perimeter_reflection(self):
        for i in range(6):
            self.assertEqual(p(-q_of_vertex(i)), p(q_of_vertex((-i) % 6)))

if __name__ == "__main__":
    unittest.main()
