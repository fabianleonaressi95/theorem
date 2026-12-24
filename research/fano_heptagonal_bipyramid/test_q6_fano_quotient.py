import unittest

from q6_fano_quotient import (
    audit_q6_fano_quotient, apply_matrix, diagonal_action, fiber,
    fano_point, invertible_matrices, q6_states, quotient_map, swap_state,
)


class Q6FanoQuotientTests(unittest.TestCase):
    def test_exact_fiber_partition(self):
        states = q6_states()
        self.assertEqual(len(states), 64)
        fibers = [fiber(v) for v in range(8)]
        self.assertTrue(all(len(item) == 8 for item in fibers))
        self.assertEqual(set().union(*fibers), set(states))
        self.assertEqual(sum(map(len, fibers)), 64)
        self.assertEqual(fiber(0), frozenset((x, x) for x in range(8)))

    def test_seven_fano_points_and_eight_exceptional_states(self):
        points = {fano_point(state) for state in q6_states()}
        self.assertEqual(points, {None, 1, 2, 3, 4, 5, 6, 7})
        self.assertEqual(sum(fano_point(s) is None for s in q6_states()), 8)
        self.assertEqual(sum(fano_point(s) is not None for s in q6_states()), 56)

    def test_refines_the_q6_1_plus_7_plus_7_plus_49_partition(self):
        zero = fiber(0)
        self.assertEqual(sum(1 for x, y in zero if x == 0 and y == 0), 1)
        self.assertEqual(sum(1 for x, y in zero if x != 0 and y != 0), 7)
        for value in range(1, 8):
            current = fiber(value)
            self.assertEqual(sum(1 for x, y in current if x != 0 and y == 0), 1)
            self.assertEqual(sum(1 for x, y in current if x == 0 and y != 0), 1)
            self.assertEqual(sum(1 for x, y in current if x != 0 and y != 0), 6)

    def test_diagonal_gl32_equivariance(self):
        matrices = invertible_matrices()
        self.assertEqual(len(matrices), 168)
        for g in matrices:
            for state in q6_states():
                self.assertEqual(
                    quotient_map(diagonal_action(g, state)),
                    apply_matrix(g, quotient_map(state)),
                )

    def test_factor_swap_invariance(self):
        for state in q6_states():
            self.assertEqual(quotient_map(swap_state(state)), quotient_map(state))

    def test_full_certificate(self):
        result = audit_q6_fano_quotient()
        self.assertTrue(all(value is True for value in result.values()
                            if isinstance(value, bool)))
        self.assertEqual(result["gl32_order"], 168)
        self.assertEqual(result["nonkernel_states_count"], 56)


if __name__ == "__main__":
    unittest.main()
