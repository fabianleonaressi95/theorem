import unittest
from fractions import Fraction


N = (1, 1, 1)


def cyclic(v):
    x, y, z = v
    return (z, x, y)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def project(v):
    s = sum(v)
    return tuple(Fraction(v[i]) - Fraction(s, 3) for i in range(3))


def orbit(v):
    out = []
    x = v
    for _ in range(3):
        out.append(x)
        x = cyclic(x)
    return out


class TestJessenC3Triphase(unittest.TestCase):
    def test_twelve_vertices_four_c3_orbits(self):
        seeds = [(2, 1, 0), (-2, -1, 0), (2, -1, 0), (-2, 1, 0)]
        vertices = [v for seed in seeds for v in orbit(seed)]
        self.assertEqual(len(set(vertices)), 12)
        self.assertEqual({dot(v, v) for v in vertices}, {5})

    def test_first_projected_triphase(self):
        w = [project(v) for v in orbit((2, 1, 0))]
        self.assertEqual(w, [(Fraction(1), Fraction(0), Fraction(-1)),
                             (Fraction(-1), Fraction(1), Fraction(0)),
                             (Fraction(0), Fraction(-1), Fraction(1))])
        for x in w:
            self.assertEqual(dot(x, x), 2)
        for i in range(3):
            self.assertEqual(tuple(sum(w[k][j] for k in range(3)) for j in range(3)),
                             (Fraction(0),) * 3)
            for j in range(i + 1, 3):
                self.assertEqual(dot(w[i], w[j]), -1)

    def test_second_projected_triphase(self):
        q = [project(v) for v in orbit((2, -1, 0))]
        self.assertEqual({dot(x, x) for x in q}, {Fraction(14, 3)})
        for i in range(3):
            for j in range(i + 1, 3):
                self.assertEqual(dot(q[i], q[j]), Fraction(-7, 3))
        self.assertEqual(tuple(sum(q[k][j] for k in range(3)) for j in range(3)),
                         (Fraction(0),) * 3)

    def test_two_hexagon_radii(self):
        radii_squared = {dot(project(v), project(v))
                         for seed in [(2, 1, 0), (2, -1, 0)]
                         for v in orbit(seed) + orbit(tuple(-x for x in seed))}
        self.assertEqual(radii_squared, {Fraction(2), Fraction(14, 3)})
        self.assertEqual({6 * r for r in radii_squared}, {12, 28})

    def test_phase_gram_spectrum_polynomial(self):
        # W = 3I - J. Its common-mode eigenvalue is 0 and
        # its two balanced-mode eigenvalues are 3.
        f0 = Fraction(1, 2)
        f3 = Fraction(1, 2) + Fraction(3, 120) + Fraction(9, 240)
        self.assertEqual(f0, Fraction(1, 2))
        self.assertEqual(f3, Fraction(9, 16))

    def test_k3_adjacency_polynomial_values(self):
        f2 = Fraction(1, 2) + Fraction(2, 120) + Fraction(4, 240)
        fm1 = Fraction(1, 2) - Fraction(1, 120) + Fraction(1, 240)
        self.assertEqual(f2, Fraction(8, 15))
        self.assertEqual(fm1, Fraction(119, 240))


if __name__ == "__main__":
    unittest.main()
