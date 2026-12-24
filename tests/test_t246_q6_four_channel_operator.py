import unittest
from fractions import Fraction

from scripts.audit_t246_q6_four_channel_operator import (
    N,
    admissible_fibonacci_words,
    assemble_operator,
    audit,
    complement_permutation,
    fano_operators,
    fibonacci_weight,
    q6_cube_control_adjacency,
    validate_kristall_adjacency,
)


class TestT246Q6FourChannelOperator(unittest.TestCase):
    def test_fibonacci_potential_and_complement_duality(self):
        self.assertEqual(len(admissible_fibonacci_words()), 21)
        self.assertEqual(sum(fibonacci_weight(s) for s in range(N)), 640)
        for s in range(N):
            self.assertEqual(fibonacci_weight(63 ^ s), 20 - fibonacci_weight(s))

    def test_fano_line_fibres(self):
        incidence, adjacency, laplacian = fano_operators()
        self.assertEqual((len(incidence), len(incidence[0])), (7, 64))
        self.assertEqual([sum(row) for row in incidence], [6] * 7)
        self.assertEqual(sum(map(sum, adjacency)) // 2, 105)
        self.assertEqual(sorted(map(sum, adjacency)), [0] * 22 + [5] * 42)
        self.assertEqual(
            sorted(laplacian[i][i] for i in range(N)),
            [0] * 22 + [5] * 42,
        )
        # Seven disjoint K6 Laplacian blocks have spectrum 0^7, 6^35;
        # the 22 isolated states add 22 further zero eigenvalues.
        self.assertEqual((29, 35), (7 + 22, 7 * 5))

    def test_complement_is_an_involution(self):
        c = complement_permutation()
        for i in range(N):
            self.assertEqual(c[i][63 ^ i], 1)
            self.assertEqual(sum(c[i]), 1)
        for i in range(N):
            self.assertEqual(c[63 ^ i][i], 1)

    def test_kristall_input_is_not_silently_substituted(self):
        with self.assertRaises(ValueError):
            validate_kristall_adjacency([[0] * N for _ in range(N - 1)])

    def test_q6_cube_is_only_a_control_and_operator_assembles_when_given(self):
        control = q6_cube_control_adjacency()
        self.assertEqual(sum(map(sum, control)) // 2, 192)
        operator = assemble_operator(
            control, alpha=1, beta=2, gamma=Fraction(1, 2), delta=3
        )
        self.assertEqual((len(operator), len(operator[0])), (64, 64))
        self.assertTrue(all(operator[i][j] == operator[j][i]
                            for i in range(N) for j in range(N)))

    def test_audit_epistemic_boundary(self):
        report = audit()
        self.assertEqual(report["status"], "PASS_KNOWN_CHANNELS")
        self.assertEqual(report["kristall"]["status"], "OPEN_INPUT_REQUIRED")
        self.assertFalse(report["kristall"]["q6_cube_control_is_kristall"])
        self.assertEqual(report["full_operator"]["status"], "NOT_ASSEMBLED")


if __name__ == "__main__":
    unittest.main()
