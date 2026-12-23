import unittest

from scripts.audits.t316_cubical_gl32_obstruction import (
    build_audit, enumerate_gl32, prime_factors,
)


class TestT316CubicalGL32Obstruction(unittest.TestCase):
    def test_gl32_order_by_explicit_matrix_enumeration(self):
        self.assertEqual(len(enumerate_gl32()), 168)

    def test_exact_group_order_factorizations(self):
        result = build_audit()
        self.assertEqual(result["Aut(Q6)_order"], 46080)
        self.assertEqual(result["GL(3,2)_order"], 168)
        self.assertEqual(prime_factors(168), {2: 3, 3: 1, 7: 1})
        self.assertEqual(prime_factors(46080), {2: 10, 3: 2, 5: 1})

    def test_no_cubical_automorphism_embedding(self):
        self.assertFalse(build_audit()["GL32_embeds_in_Aut_Q6"])


if __name__ == "__main__":
    unittest.main()
