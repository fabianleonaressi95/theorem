import unittest

from q6_cubical_chain_map import (
    audit_cellular_quotient, boundary_of_image, cubical_boundary,
    cubical_cells, graph_laplacian, pullback_vertex_function,
    quotient_cell, quotient_vertex, push_boundary, section_cell,
)


class Q6CubicalChainMapTests(unittest.TestCase):
    def test_q6_and_q3_cell_counts(self):
        self.assertEqual([len(cubical_cells(6, k)) for k in range(3)],
                         [64, 192, 240])
        self.assertEqual([len(cubical_cells(3, k)) for k in range(3)],
                         [8, 12, 6])

    def test_vertex_fibers_have_eight_lifts(self):
        for target_vertex in range(8):
            self.assertEqual(
                sum(1 for source_vertex in cubical_cells(6, 0)
                    if quotient_cell(source_vertex)[0] == (target_vertex, ())),
                8,
            )

    def test_boundary_squared_is_zero(self):
        for dimension in (3, 6):
            for cell in cubical_cells(dimension, 2):
                total = {}
                for face, coefficient in cubical_boundary(cell).items():
                    for subface, subcoefficient in cubical_boundary(face).items():
                        total[subface] = total.get(subface, 0) + coefficient * subcoefficient
                self.assertFalse(any(total.values()))

    def test_quotient_is_a_chain_map(self):
        for degree in (1, 2):
            for cell in cubical_cells(6, degree):
                self.assertEqual(push_boundary(cell), boundary_of_image(cell))

    def test_degenerate_and_nondegenerate_square_counts(self):
        squares = cubical_cells(6, 2)
        degenerate = [cell for cell in squares if quotient_cell(cell)[0] is None]
        nondegenerate = [cell for cell in squares if quotient_cell(cell)[0] is not None]
        self.assertEqual(len(degenerate), 48)
        self.assertEqual(len(nondegenerate), 192)
        target = cubical_cells(3, 2)
        self.assertTrue(all(
            sum(1 for cell in nondegenerate if quotient_cell(cell)[0] == t) == 32
            for t in target
        ))

    def test_cellular_section(self):
        for degree in range(3):
            for cell in cubical_cells(3, degree):
                self.assertEqual(quotient_cell(section_cell(cell)), (cell, 1))

    def test_vertex_laplacian_scaling(self):
        values = {v: (7 * v * v + 3 * v + 2) % 19 for v in range(8)}
        pulled = pullback_vertex_function(values)
        lhs = graph_laplacian(pulled, 6)
        target_laplacian = graph_laplacian(values, 3)
        rhs = {v: 2 * target_laplacian[quotient_vertex(v)] for v in range(64)}
        self.assertEqual(lhs, rhs)

    def test_full_certificate(self):
        result = audit_cellular_quotient()
        self.assertTrue(all(value is True for value in result.values()
                            if isinstance(value, bool)))
        self.assertEqual(result["degenerate_source_squares"], 48)


if __name__ == "__main__":
    unittest.main()
