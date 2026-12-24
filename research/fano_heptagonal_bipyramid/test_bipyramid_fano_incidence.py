import unittest

from bipyramid_fano_incidence import (
    FANO_POINTS, all_fano_lines, bipyramid_edges, bipyramid_faces,
    face_line, fano_line, certificate,
)


class HeptagonalBipyramidFanoIncidenceTests(unittest.TestCase):
    def test_fano_point_labels_are_seven_distinct_nonzero_vectors(self):
        self.assertEqual(len(set(FANO_POINTS)), 7)
        self.assertNotIn(0, FANO_POINTS)

    def test_seven_distinct_fano_lines(self):
        self.assertEqual(len(all_fano_lines()), 7)

    def test_bipyramid_cell_counts(self):
        self.assertEqual((9, len(bipyramid_edges()), len(bipyramid_faces())),
                         (9, 21, 14))

    def test_euler_characteristic_is_two(self):
        self.assertEqual(9 - len(bipyramid_edges()) + len(bipyramid_faces()), 2)

    def test_each_equatorial_edge_completes_to_a_fano_line(self):
        for i in range(7):
            line = fano_line(i)
            self.assertTrue({FANO_POINTS[i], FANO_POINTS[(i + 1) % 7]}.issubset(line))
            self.assertEqual(len(line), 3)

    def test_equatorial_edges_and_fano_lines_are_bijective(self):
        self.assertEqual(len({fano_line(i) for i in range(7)}), 7)

    def test_each_face_maps_to_line_containing_its_base_edge(self):
        for pole, i, j in bipyramid_faces():
            self.assertIn(pole, ("N", "S"))
            self.assertEqual(j, (i + 1) % 7)
            self.assertTrue(
                {FANO_POINTS[i], FANO_POINTS[j]}.issubset(face_line((pole, i, j)))
            )

    def test_each_fano_line_has_exactly_two_face_preimages(self):
        for i in range(7):
            self.assertEqual(
                sum(face_line(face) == fano_line(i) for face in bipyramid_faces()),
                2,
            )

    def test_cycle_rotation_is_fano_equivariant(self):
        for i in range(7):
            shifted = frozenset(
                FANO_POINTS[(j + 1) % 7] for j in (i, i + 1, i + 3)
            )
            self.assertEqual(fano_line(i + 1), shifted)

    def test_certificate_scope_and_counts(self):
        c = certificate()
        self.assertEqual(c["euler_characteristic"], 2)
        self.assertTrue(c["equatorial_edge_to_fano_line_bijective"])
        self.assertTrue(c["every_face_base_edge_in_its_fano_line"])
        self.assertTrue(c["each_fano_line_has_one_equatorial_edge"])
        self.assertTrue(c["rotation_equivariant"])
        self.assertEqual(c["face_to_line_fibre_sizes"], [2] * 7)


if __name__ == "__main__":
    unittest.main()
