import itertools
import unittest
import numpy as np
import sympy as sp

from scripts.audits.q6_t245_orbit_representation import irreducible_characters


class T245RepresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = sp.Matrix([[-1, 0, 0], [0, 0, 1], [0, -1, 0]])
        s = sp.diag(-1, -1, 1)
        z = -sp.eye(3)
        cls.group = []
        for a, b, c in itertools.product(range(4), range(2), range(2)):
            S = (r ** a) * (s ** b) * (z ** c)
            cls.group.append((np.array(S.tolist(), dtype=int), None))

    def test_ten_irreducible_characters_are_orthonormal(self):
        chars, coords = irreducible_characters(self.group)
        self.assertEqual(len(chars), 10)
        self.assertEqual(len(set(coords.values())), 16)
        names = list(chars)
        for i, left in enumerate(names):
            for right in names[i:]:
                inner = sp.Rational(sum(chars[left][k] * chars[right][k]
                                        for k in range(16)), 16)
                self.assertEqual(inner, 1 if left == right else 0)

    def test_regular_character_contains_each_irrep_with_its_dimension(self):
        chars, _ = irreducible_characters(self.group)
        regular = [16] + [0] * 15
        dimensions = {n: (2 if n.startswith("2d_") else 1) for n in chars}
        multiplicities = {
            n: sp.Rational(sum(regular[k] * chars[n][k]
                               for k in range(16)), 16)
            for n in chars
        }
        self.assertTrue(all(multiplicities[n] == dimensions[n] for n in chars))
        self.assertEqual(sum(dimensions[n] * multiplicities[n] for n in chars), 16)


if __name__ == "__main__":
    unittest.main()
