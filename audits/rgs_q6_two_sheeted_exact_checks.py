"""Exact finite checks for the Q6 two-sheeted constructions.

Run:
    python audits/rgs_q6_two_sheeted_exact_checks.py

Uses only the Python standard library. These checks certify finite combinatorics
and the 2x2 finite operator; they do not establish a Lorentzian spectral triple,
a continuum limit, a wormhole, or physical validity.
"""
from __future__ import annotations

import cmath
import itertools
import unittest


N = 6
VERTICES = tuple(range(1 << N))


def q6_edges():
    """Undirected hypercube edges, each represented once as (u, v), u < v."""
    return tuple(
        (u, u ^ (1 << bit))
        for u in VERTICES
        for bit in range(N)
        if u < (u ^ (1 << bit))
    )


def disjoint_double_q6():
    """Two disconnected copies; vertices are (sheet, q6_vertex)."""
    vertices = tuple((sheet, v) for sheet in (0, 1) for v in VERTICES)
    edges = tuple(
        ((sheet, u), (sheet, v))
        for sheet in (0, 1)
        for u, v in q6_edges()
    )
    return vertices, edges


def cartesian_double_q6():
    """Cartesian product Q6 □ K2, with one matched cross-sheet edge per vertex."""
    vertices, within_edges = disjoint_double_q6()
    cross_edges = tuple(((0, v), (1, v)) for v in VERTICES)
    return vertices, within_edges + cross_edges


def components(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    unseen = set(vertices)
    result = []
    while unseen:
        root = unseen.pop()
        stack = [root]
        component = {root}
        while stack:
            u = stack.pop()
            for v in adjacency[u] & unseen:
                unseen.remove(v)
                component.add(v)
                stack.append(v)
        result.append(component)
    return result


def finite_dirac(m: complex):
    """Return D_F = [[0,m],[conjugate(m),0]] as immutable rows."""
    return ((0j, complex(m)), (complex(m).conjugate(), 0j))


def mat2_hermitian(matrix, tol=1e-12):
    return (
        abs(matrix[0][0] - matrix[0][0].conjugate()) <= tol
        and abs(matrix[1][1] - matrix[1][1].conjugate()) <= tol
        and abs(matrix[0][1] - matrix[1][0].conjugate()) <= tol
    )


def mat2_eigenvalues_hermitian_offdiag(matrix):
    """Exact-form eigenvalues for [[0,m],[conj(m),0]]."""
    m = matrix[0][1]
    return (-abs(m), abs(m))


class Q6TwoSheetExactChecks(unittest.TestCase):
    def test_q6_base_counts(self):
        edges = q6_edges()
        self.assertEqual(len(VERTICES), 64)
        self.assertEqual(len(edges), 192)
        degrees = [0] * 64
        for u, v in edges:
            degrees[u] += 1
            degrees[v] += 1
        self.assertEqual(set(degrees), {6})
        self.assertEqual(len(components(VERTICES, edges)), 1)

    def test_disjoint_double_counts_and_connectivity(self):
        vertices, edges = disjoint_double_q6()
        self.assertEqual(len(vertices), 128)
        self.assertEqual(len(edges), 384)
        self.assertEqual(len(components(vertices, edges)), 2)
        sheet_sets = {frozenset(x[0] for x in component) for component in components(vertices, edges)}
        self.assertEqual(sheet_sets, {frozenset({0}), frozenset({1})})
        self.assertEqual(sorted(len(component) for component in components(vertices, edges)), [64, 64])

    def test_cartesian_double_counts_and_degree(self):
        vertices, edges = cartesian_double_q6()
        self.assertEqual(len(vertices), 128)
        self.assertEqual(len(edges), 448)
        self.assertEqual(len(components(vertices, edges)), 1)
        degrees = {v: 0 for v in vertices}
        for u, v in edges:
            degrees[u] += 1
            degrees[v] += 1
        self.assertEqual(set(degrees.values()), {7})

    def test_cartesian_double_has_64_matching_cross_edges(self):
        _, edges = cartesian_double_q6()
        cross = [(u, v) for u, v in edges if u[0] != v[0]]
        self.assertEqual(len(cross), 64)
        self.assertEqual({(u[1], v[1]) for u, v in cross}, {(v, v) for v in VERTICES})

    def test_finite_dirac_is_hermitian_and_has_plus_minus_abs_m(self):
        for m in (0, 1, -2, 1 + 2j, -0.5j):
            d = finite_dirac(m)
            self.assertTrue(mat2_hermitian(d))
            eigenvalues = mat2_eigenvalues_hermitian_offdiag(d)
            self.assertAlmostEqual(eigenvalues[0], -abs(m))
            self.assertAlmostEqual(eigenvalues[1], abs(m))

    def test_zero_coupling_decouples_finite_sheets(self):
        d = finite_dirac(0)
        self.assertEqual(d, ((0j, 0j), (0j, 0j)))
        self.assertEqual(mat2_eigenvalues_hermitian_offdiag(d), (0.0, 0.0))

    def test_nonzero_coupling_is_off_diagonal_only(self):
        d = finite_dirac(2 - 3j)
        self.assertEqual(d[0][0], 0j)
        self.assertEqual(d[1][1], 0j)
        self.assertNotEqual(d[0][1], 0j)
        self.assertEqual(d[1][0], d[0][1].conjugate())


if __name__ == "__main__":
    unittest.main(verbosity=2)
