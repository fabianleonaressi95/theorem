"""Structural support checks for the representative link-generator matrix."""
import unittest

from audits import rgs_q6_cubical_cartan_2_2_link_generator_matrix as matrix


class Cubical22LinkGeneratorMatrixTests(unittest.TestCase):
    def test_representative_link_coverage(self):
        links = matrix.representative_links()
        self.assertEqual(len(links), 24)
        self.assertEqual(
            sorted(set(weight for _, weight in links)), [0, 1, 2, 5]
        )
        for key, _ in links:
            self.assertEqual(len(matrix.incident_cells(key)), 10)

    def test_required_upper_faces_are_well_formed(self):
        for key, _ in matrix.representative_links():
            cells = matrix.incident_cells(key)
            faces = matrix.required_upper_faces(cells)
            self.assertTrue(faces)
            self.assertTrue(all(i < j for _, i, j in faces))


if __name__ == "__main__":
    unittest.main(verbosity=2)
