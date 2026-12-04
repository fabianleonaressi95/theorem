import unittest
import numpy as np
from scipy.sparse import eye
from scipy.sparse import eye

from scripts.audit_rgs_q6_oh16_anisotropic_triplets import (
    _induced_vertex_permutation, _q6_adjacency, _cube_affine_map, _edge_action
)
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement


class TestRGSQ6OH16AnisotropicTriplets(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.induced = _induced_vertex_permutation()
        cls.coarse = build_q6_two_skeleton_refinement(1)
        cls.adjacency = _q6_adjacency()

    def test_t113d_selects_exactly_sixteen_of_forty_eight(self):
        preserved = []
        for matrix, p in self.induced:
            P = np.zeros((64, 64), dtype=np.int8)
            P[p, np.arange(64)] = 1
            if np.array_equal(P @ self.adjacency @ P.T, self.adjacency):
                preserved.append((matrix, p))
        self.assertEqual(len(self.induced), 48)
        self.assertEqual(len(preserved), 16)
        selected = {tuple(int(x) for x in p) for _, p in preserved}
        self.assertIn(tuple(range(64)), selected)
        for _, p in preserved:
            for _, q in preserved:
                self.assertIn(tuple(int(x) for x in p[q]), selected)

    def test_selected_maps_extend_as_signed_cube_isometries(self):
        identity = eye(192, format="csr", dtype=np.int8)
        for _, p in self.induced:
            P = np.zeros((64, 64), dtype=np.int8)
            P[p, np.arange(64)] = 1
            if not np.array_equal(P @ self.adjacency @ P.T, self.adjacency):
                continue
            transform, _ = _cube_affine_map(self.coarse, p)
            self.assertTrue(all(transform(v) == self.coarse.vertices[int(p[i])]
                                for i, v in enumerate(self.coarse.vertices)))
            T1 = _edge_action(self.coarse, transform)
            self.assertEqual(T1.shape, (192, 192))
            self.assertEqual((T1.T @ T1 - identity).nnz, 0)


if __name__ == "__main__":
    unittest.main()
