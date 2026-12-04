import unittest

from scripts.audit_q3_tetrahedron_geometric_incidence import (
    centroid_parallelotope_residual,
    face_incidence,
    q3_edges,
)


class TestQ3TetrahedronGeometricIncidence(unittest.TestCase):
    def test_q3_has_twelve_edges(self):
        self.assertEqual(len(q3_edges()), 12)

    def test_two_tetrahedra_sharing_one_face(self):
        tets = [
            {"id": "a", "vertices": [0, 1, 2, 3]},
            {"id": "b", "vertices": [0, 1, 2, 4]},
        ]
        incidence = face_incidence(tets)
        shared = [ids for ids in incidence.values() if len(ids) == 2]
        self.assertEqual(shared, [["a", "b"]])

    def test_cube_vertices_satisfy_parallelotope_identity(self):
        centroids = {
            bits: tuple(float(int(bit)) for bit in bits)
            for bits in (f"{i:03b}" for i in range(8))
        }
        self.assertAlmostEqual(centroid_parallelotope_residual(centroids), 0.0)

    def test_perturbed_cube_breaks_parallelotope_identity(self):
        centroids = {
            bits: tuple(float(int(bit)) for bit in bits)
            for bits in (f"{i:03b}" for i in range(8))
        }
        centroids["111"] = (1.0, 1.0, 1.25)
        self.assertGreater(centroid_parallelotope_residual(centroids), 0.0)


if __name__ == "__main__":
    unittest.main()
