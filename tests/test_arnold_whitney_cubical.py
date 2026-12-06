#!/usr/bin/env python3
"""Tests for cubical Whitney forms and the cup/wedge identity (A3/A4)."""
import unittest

from scripts.arnold_whitney_cubical import (
    check_wedge_cup_identity, integrate_over_cell, wedge, whitney_form,
)
from scripts.arnold_cubical_cup_product import cube_complex


class TestWhitneyBasics(unittest.TestCase):
    def test_w0cochain_hat(self):
        # vertex fixed at 0 -> W = 1 - x ; fixed at 1 -> W = x
        cells = cube_complex(1)
        W0 = whitney_form({cells[0][0]: 1.0}, 0, 1)
        W1 = whitney_form({cells[0][1]: 1.0}, 0, 1)
        self.assertEqual(W0[()], {(0,): 1.0, (1,): -1.0})
        self.assertEqual(W1[()], {(1,): 1.0})

    def test_wedge_repeated_axis_zero(self):
        cells = cube_complex(2)
        a = whitney_form({cells[1][0]: 1.0}, 1, 2)
        b = whitney_form({cells[1][0]: 1.0}, 1, 2)
        w = wedge(a, b)
        # both are 1-forms; wedge of a 1-form with itself on same axes -> 0
        # unless axes differ; with single basis element result must vanish
        total = sum(sum(abs(c) for c in P.values()) for P in w.values())
        self.assertAlmostEqual(total, 0.0, places=12)


class TestCupWedgeIdentity(unittest.TestCase):
    def test_2cube_all(self):
        for p in range(2):
            for q in range(2 - p):
                err, _ = check_wedge_cup_identity(2, p, q, seed=p + q)
                self.assertLess(err, 1e-12, f"p={p} q={q}")

    def test_3cube_all(self):
        for p in range(3):
            for q in range(3 - p):
                err, _ = check_wedge_cup_identity(3, p, q, seed=p * 3 + q)
                self.assertLess(err, 1e-12, f"p={p} q={q}")

    def test_q6_spread(self):
        for p, q in ((0, 0), (1, 1), (2, 2), (1, 2), (0, 3), (3, 0)):
            err, _ = check_wedge_cup_identity(6, p, q, seed=p * 10 + q)
            self.assertLess(err, 1e-11, f"p={p} q={q}")


if __name__ == "__main__":
    unittest.main()
