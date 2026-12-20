import unittest
from scripts.audit_t256_q6_complement_parity import audit, complement_pairs, fano_operators, parity_blocks
from scripts.audit_t246_q6_four_channel_operator import N, complement_permutation, fibonacci_weight

class TestT256Q6ComplementParity(unittest.TestCase):
    def test_complement_has_32_pairs(self):
        self.assertEqual(len(complement_pairs()), 32)

    def test_centered_fibonacci_is_complement_odd(self):
        for s in range(N):
            self.assertEqual(fibonacci_weight(63 ^ s) - 10, -(fibonacci_weight(s) - 10))

    def test_fano_channel_has_nonzero_cross_parity_blocks(self):
        blocks = parity_blocks(fano_operators()[2])
        self.assertEqual([sum(x != 0 for row in b for x in row) for b in blocks], [195, 156, 156, 171])
        self.assertEqual(blocks[1], [list(row) for row in zip(*blocks[2])])

    def test_complement_is_diagonal_in_its_own_parity_basis(self):
        blocks = parity_blocks(complement_permutation())
        self.assertEqual([sum(x != 0 for row in b for x in row) for b in blocks], [32, 0, 0, 32])

    def test_audit_epistemic_boundary(self):
        report = audit()
        self.assertEqual(report["status"], "PASS_EXACT_COMPLEMENT_PARITY_AUDIT")
        self.assertEqual(report["kristall_channel"]["status"], "OPEN_INPUT_REQUIRED")
        self.assertEqual(report["full_four_channel_spectrum"], "OPEN")

if __name__ == "__main__":
    unittest.main()
