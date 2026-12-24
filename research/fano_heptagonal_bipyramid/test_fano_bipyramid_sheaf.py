import unittest

from fano_bipyramid_sheaf import (
    audit, bipyramid, fano_lines, singer_cycle, sheaf_weights,
)


class FanoBipyramidAuditTests(unittest.TestCase):
    def test_fano_plane(self):
        self.assertEqual(len(fano_lines()), 7)
        self.assertEqual(len(singer_cycle()), 7)

    def test_bipyramid_f_vector(self):
        vertices, edges, faces = bipyramid()
        self.assertEqual((len(vertices), len(edges), len(faces)), (9, 21, 14))
        self.assertEqual(len(vertices) - len(edges) + len(faces), 2)

    def test_sheaf_weights(self):
        self.assertEqual(len(sheaf_weights()), 9)
        self.assertTrue(all(value > 0 for value in sheaf_weights().values()))

    def test_full_audit(self):
        result = audit()
        self.assertTrue(all(value is True for key, value in result.items()
                            if isinstance(value, bool)))
        self.assertEqual(result["euler_characteristic"], 2)


if __name__ == "__main__":
    unittest.main()
