"""Regression tests for the exact C60 cellular complex."""
import unittest

from src.c60_cell_complex import build_c60_complex, icosahedron_graph


class TestC60Complex(unittest.TestCase):
    def test_icosahedron(self):
        graph = icosahedron_graph()
        self.assertEqual(len(graph), 12)
        self.assertEqual(sum(map(len, graph)) // 2, 30)
        self.assertTrue(all(len(row) == 5 for row in graph))

    def test_fullerene_inventory_and_chain_condition(self):
        c60 = build_c60_complex()
        self.assertEqual(c60.counts, (60, 90, 32))
        self.assertEqual(c60.face_sizes.count(5), 12)
        self.assertEqual(c60.face_sizes.count(6), 20)
        self.assertEqual(c60.validate()["euler_characteristic"], True)
        self.assertEqual(c60.validate()["d1_d0_zero"], True)

    def test_each_vertex_has_degree_three(self):
        c60 = build_c60_complex()
        degree = [0] * 60
        for a, b in c60.edges:
            degree[a] += 1
            degree[b] += 1
        self.assertEqual(degree, [3] * 60)

    def test_each_edge_borders_two_faces(self):
        c60 = build_c60_complex()
        for e in range(90):
            self.assertEqual(sum(row[e] != 0 for row in c60.d1), 2)


if __name__ == "__main__":
    unittest.main()
