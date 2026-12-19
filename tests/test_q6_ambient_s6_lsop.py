import unittest

from scripts.audits.q6_ambient_s6_lsop import audit, read_matrix


class Q6AmbientS6LSOPTests(unittest.TestCase):
    def test_exact_matrix_shape_and_entries(self):
        matrix = read_matrix()
        self.assertEqual(len(matrix), 7)
        self.assertTrue(all(len(row) == 538 for row in matrix))
        self.assertEqual(matrix[0], (1,) * 538)
        self.assertEqual(matrix[1], tuple(range(1, 539)))

    def test_every_facet_restriction_is_nonsingular(self):
        report = audit()
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")
        self.assertEqual(report["facets_checked"], 46080)
        self.assertTrue(report["all_facet_restrictions_nonsingular"])
        self.assertEqual(report["matrix_shape"], [7, 538])


if __name__ == "__main__":
    unittest.main()
