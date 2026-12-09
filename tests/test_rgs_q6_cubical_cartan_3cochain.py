import itertools
import unittest

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c


class Q6CubicalCartan3CochainTests(unittest.TestCase):
    def test_cell_counts_and_antisymmetry(self):
        faces = c.all_face_wedge_coframes()
        residuals = c.all_covariant_three_cell_residuals()
        self.assertEqual(len(c.q6_three_cells()), 160)
        self.assertEqual(len(faces), 240)
        self.assertEqual(len(residuals), 160)
        for B in faces.values():
            for a in range(4):
                self.assertAlmostEqual(B[a][a], 0.0, places=12)
                for b in range(4):
                    self.assertAlmostEqual(B[a][b], -B[b][a], places=12)
        for B in residuals.values():
            for a in range(4):
                self.assertAlmostEqual(B[a][a], 0.0, places=10)

    def test_flat_exact_coframe_has_zero_D_E_wedge_E(self):
        flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
        residuals = c.all_covariant_three_cell_residuals(
            flat, q.EDGE_COFRAMES)
        self.assertLess(c.max_bivector_norm(residuals), 2e-10)

    def test_face_wedge_gauge_covariance(self):
        gauge = {
            v: q.mm(q.boost(v % 3, 0.001 * ((v % 5) + 1)),
                    q.rotation((v + 1) % 3, 0.001 * ((v % 7) + 1)))
            for v in range(64)
        }
        Uprime = q.gauge_transform_links(q.LINKS, gauge)
        Eprime = q.gauge_transform_coframe(q.EDGE_COFRAMES, gauge)
        before = c.all_face_wedge_coframes()
        after = c.all_face_wedge_coframes(Uprime, Eprime)
        for (base, i, j), B in before.items():
            expected = c.transport_bivector(gauge[base], B)
            for a in range(4):
                for b in range(4):
                    self.assertAlmostEqual(after[(base, i, j)][a][b],
                                           expected[a][b], places=7)

    def test_covariant_3cochain_gauge_covariance(self):
        gauge = {
            v: q.mm(q.boost(v % 3, 0.001 * ((v % 5) + 1)),
                    q.rotation((v + 1) % 3, 0.001 * ((v % 7) + 1)))
            for v in range(64)
        }
        self.assertLess(c.gauge_covariance_error(gauge), 2e-6)

    def test_boundary_signs_match_ordinary_cubical_incidence_when_flat(self):
        flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
        # Arbitrary constant face bivector by orientation has zero boundary.
        face_data = {}
        for base, i, j in c.q6_face_indices():
            B = tuple(tuple((a + 1) * (b + 2) * (1 if i < j else -1)
                            if a != b else 0.0
                            for b in range(4)) for a in range(4))
            face_data[(base, i, j)] = B
        for base, axes in c.q6_three_cells():
            D = c.covariant_coboundary_2_to_3(base, axes, face_data, flat)
            for row in D:
                for value in row:
                    self.assertAlmostEqual(value, 0.0, places=12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
