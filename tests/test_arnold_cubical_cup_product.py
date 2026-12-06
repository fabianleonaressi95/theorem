#!/usr/bin/env python3
"""Tests for Arnold's cubical cup product (Def. 3.2.1) and Leibniz."""
import unittest

import numpy as np

from scripts.arnold_cubical_cup_product import (
    cell_id, coboundary, cochain_maxdiff, cube_complex, cup_cochain,
    cup_product, check_leibniz, random_cochain,
)


class TestComplex(unittest.TestCase):
    def test_f_vector_3cube(self):
        cells = cube_complex(3)
        self.assertEqual([len(cells[k]) for k in range(4)], [8, 12, 6, 1])

    def test_f_vector_q6(self):
        cells = cube_complex(6)
        self.assertEqual([len(cells[k]) for k in range(7)],
                         [64, 192, 240, 160, 60, 12, 1])

    def test_cell_id_canonical(self):
        a = cell_id({0: 0, 2: 1}, {1})
        b = cell_id({2: 1, 0: 0}, {1})
        self.assertEqual(a, b)


class TestCupProductBasics(unittest.TestCase):
    def test_0cup0_is_pointwise(self):
        # cup of two 0-cochains is the pointwise product (degree 0)
        cells = cube_complex(1)
        alpha = {c: 1.0 for c in cells[0]}
        beta = {c: 2.0 for c in cells[0]}
        out = cup_cochain(alpha, beta, cells, 0, 0)
        self.assertEqual(len(out), 2)
        for v in out.values():
            self.assertAlmostEqual(v, 2.0, places=12)

    def test_coboundary_constant_zero(self):
        cells = cube_complex(2)
        alpha = {c: 1.0 for c in cells[0]}
        d = coboundary(alpha, cells, 0)
        for v in d.values():
            self.assertAlmostEqual(v, 0.0, places=12)


class TestLeibniz(unittest.TestCase):
    def test_3cube_all_degrees(self):
        for p in range(3):
            for q in range(3 - p):
                err, _, _ = check_leibniz(3, p, q, seed=p * 10 + q)
                self.assertLess(err, 1e-12, f"p={p} q={q}")

    def test_q6_spread_degrees(self):
        for p, q in ((0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (0, 3),
                     (2, 3), (1, 3), (3, 2), (0, 4), (2, 1)):
            if p + q + 1 > 6:
                continue
            err, _, _ = check_leibniz(6, p, q, seed=p * 7 + q)
            self.assertLess(err, 1e-11, f"p={p} q={q}")


if __name__ == "__main__":
    unittest.main()
