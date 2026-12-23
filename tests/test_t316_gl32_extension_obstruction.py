import unittest
from itertools import permutations
from scripts.audits.t316_gl32_extension_obstruction import (
    all_gl32, build_audit, pair_action_matrix, PAIR_TO_VECTOR, PAIRS,
)


class TestT316GL32ExtensionObstruction(unittest.TestCase):
    def test_gl32_order(self):
        self.assertEqual(len(all_gl32()), 168)

    def test_s4_pair_action_is_point_stabilizer(self):
        matrices = {pair_action_matrix(p) for p in permutations(range(4))}
        self.assertEqual(len(matrices), 24)
        self.assertTrue(all(g[0] == 1 for g in matrices))

    def test_six_axes_are_six_nonfixed_fano_points(self):
        self.assertEqual(set(PAIR_TO_VECTOR), set(range(2, 8)))
        self.assertEqual(len(PAIRS), 6)

    def test_a4_normally_generates_gl32(self):
        result = build_audit()
        self.assertEqual(result["normal_closure_of_A4_in_GL32"], 168)
        self.assertEqual(result["status"], "EXACT_FINITE_GROUP_OBSTRUCTION")


if __name__ == "__main__":
    unittest.main()
