import unittest

from scripts.audits.q6_ambient_s6_artinian_degree3_rank import (
    degree_three_rows,
    relation_column,
)


class Q6A3RankWitnessPrimitiveTests(unittest.TestCase):
    def test_square_relation_support(self):
        rows = [(0, 0, 0), (0, 0, 1), (0, 0, 2)]
        index = {monomial: i for i, monomial in enumerate(rows)}
        adjacency = [{1, 2}, {0}, {0}]
        column = relation_column((0, 0), 0, index, adjacency, prime=101)
        self.assertEqual(column, {0: 1, 1: 1, 2: 1})

    def test_edge_relation_support_uses_common_neighbors(self):
        rows = [(0, 0, 1), (0, 1, 1), (0, 1, 2)]
        index = {monomial: i for i, monomial in enumerate(rows)}
        adjacency = [{1, 2}, {0, 2}, {0, 1}]
        column = relation_column((0, 1), 0, index, adjacency, prime=101)
        self.assertEqual(column, {0: 1, 1: 1, 2: 1})

    def test_degree_three_row_count_on_small_complex(self):
        edges = [(0, 1), (0, 2), (1, 2)]
        triangles = [(0, 1, 2)]
        rows = degree_three_rows(edges, triangles)
        self.assertEqual(len(rows), 10)
        self.assertEqual(len(set(rows)), 10)
        self.assertEqual(rows, sorted(rows))


if __name__ == "__main__":
    unittest.main()
