import unittest
import numpy as np

from scripts.audit_t150_antitwin_edge_equivariance import audit_map


class T150EdgeEquivarianceTests(unittest.TestCase):
    def test_xor_maps_preserve_q6_edges(self):
        edges = []
        for g in range(64):
            for d in range(6):
                h = g ^ (1 << d)
                if g < h:
                    edges.append((g, h, d))
        edges = np.asarray(edges, dtype=int)
        self.assertEqual(edges.shape, (192, 3))
        for mask in (7, 63):
            mapped = {(int(g ^ mask), int(h ^ mask)) for g, h, _ in edges}
            self.assertEqual(len(mapped), 192)
            self.assertTrue(all((h ^ g).bit_count() == 1 for g, h in mapped))

    def test_identity_connection_is_equivariant_for_both_maps(self):
        edges = []
        for g in range(64):
            for d in range(6):
                h = g ^ (1 << d)
                if g < h:
                    edges.append((g, h, d))
        edges = np.asarray(edges, dtype=int)
        r = np.repeat(np.eye(3)[None, :, :], 192, axis=0)
        u = np.repeat(np.eye(2, dtype=complex)[None, :, :], 192, axis=0)
        for mask in (7, 63):
            result = audit_map(edges, r, u, mask)
            self.assertLess(result["SO3_identity_fibre_max_frobenius_residual"], 1e-12)
            self.assertLess(result["SU2_identity_fibre_projective_max_frobenius_residual"], 1e-12)


if __name__ == "__main__":
    unittest.main()
