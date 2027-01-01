import unittest

from scripts.audits.q6_ambient_s6_artinian_degree3_rank import (
    degree_three_rows,
    minimum_degree_row_order,
    relation_column,
    relation_support,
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
        rows = degree_three_rows(edges, triangles, n_vertices=3)
        self.assertEqual(len(rows), 10)
        self.assertEqual(len(set(rows)), 10)
        self.assertEqual(rows, sorted(rows))

    def test_row_order_is_a_stable_permutation(self):
        rows = [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 1, 1), (0, 1, 2)]
        adjacency = [{1, 2}, {0, 2}, {0, 1}]
        monomials = [(0, 0), (0, 1)]
        order, frequencies = minimum_degree_row_order(monomials, rows, adjacency)
        self.assertEqual(sorted(order), list(range(len(rows))))
        self.assertEqual(len(frequencies), len(rows))
        self.assertEqual(order, minimum_degree_row_order(monomials, rows, adjacency)[0])
        self.assertEqual(
            [rows[i] for i in order],
            sorted(rows, key=lambda row: (frequencies[rows.index(row)], rows.index(row))),
        )

    def test_relation_support_and_column_have_same_rows(self):
        rows = [(0, 0, 0), (0, 0, 1), (0, 0, 2)]
        index = {monomial: i for i, monomial in enumerate(rows)}
        adjacency = [{1, 2}, {0}, {0}]
        support = {index[triple] for _, triple in relation_support((0, 0), adjacency)}
        column = relation_column((0, 0), 0, index, adjacency, prime=101)
        self.assertEqual(set(column), support)


if __name__ == "__main__":
    unittest.main()
