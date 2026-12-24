import unittest
from q6_gl32_vertex_module_decomposition import character_decomposition


class T375RepresentationDecompositionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = character_decomposition()

    def test_group_class_sizes(self):
        c = self.c
        self.assertEqual(c["group_order"], 168)
        self.assertEqual(c["element_order_counts"],
                         {"1": 1, "2": 21, "3": 56, "4": 42, "7": 48})
        self.assertEqual(c["class_sizes"], [1, 21, 56, 42, 24, 24])

    def test_fiber_complement_character(self):
        self.assertEqual(
            self.c["fiber_complement_character_by_class"],
            [49, 9, 1, 1, 0, 0])
        self.assertEqual(
            self.c["fiber_complement_irreducible_multiplicities"],
            {"1": 2, "6": 4, "7": 1, "8": 2})

    def test_heawood_module(self):
        self.assertEqual(self.c["heawood_vertex_module_multiplicities"],
                         {"1": 2, "6": 2})
        self.assertEqual(self.c["heawood_dimension"], 14)

    def test_full_vertex_module(self):
        self.assertEqual(
            self.c["full_63_vertex_module_multiplicities"],
            {"1": 4, "6": 6, "7": 1, "8": 2})
        self.assertEqual(self.c["fiber_complement_dimension"], 49)
        self.assertEqual(self.c["full_dimension"], 63)

    def test_fixed_space_dimensions(self):
        self.assertEqual(
            self.c["fixed_space_dimensions_by_order"],
            {"1": [3], "2": [2], "3": [1], "4": [1], "7": [0]})


if __name__ == "__main__":
    unittest.main()
