#!/usr/bin/env python3
"""Tests for the volumetric collision audit primitives."""
import unittest

import numpy as np

from scripts.audit_jitterbug_extended_kinematic_closure import N_VAR, unpack
from scripts.audit_jitterbug_volumetric_collisions import (
    body_primitives, collision_audit, point_seg_dist, seg_poly_dist,
    seg_seg_dist,
)


class TestSegmentDistances(unittest.TestCase):
    def test_seg_seg_skew(self):
        # classic skew segments: distance 1
        d = seg_seg_dist(np.array([0, 0, 0.]), np.array([1, 0, 0.]),
                         np.array([0.5, 0, 1.]), np.array([0.5, 1, 1.]))
        self.assertAlmostEqual(d, 1.0, places=10)

    def test_seg_seg_intersecting(self):
        d = seg_seg_dist(np.array([0, 0, 0.]), np.array([1, 0, 0.]),
                         np.array([0.5, -1, 0.]), np.array([0.5, 1, 0.]))
        self.assertAlmostEqual(d, 0.0, places=10)

    def test_seg_seg_parallel_offset(self):
        d = seg_seg_dist(np.array([0, 0, 0.]), np.array([1, 0, 0.]),
                         np.array([0, 0, 2.]), np.array([1, 0, 2.]))
        self.assertAlmostEqual(d, 2.0, places=10)

    def test_point_seg(self):
        d = point_seg_dist(np.array([0.5, 1.0, 0.]),
                           np.array([0., 0., 0.]), np.array([1., 0., 0.]))
        self.assertAlmostEqual(d, 1.0, places=10)


class TestReferenceAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prim = body_primitives(unpack(np.zeros(N_VAR)))
        cls.res = collision_audit(cls.prim)

    def test_counts(self):
        self.assertEqual(len(self.prim["segs"]), 72)   # 48 hex + 24 VC
        self.assertEqual(len(self.prim["hex"]), 8)
        self.assertEqual(len(self.prim["points"]), 18)  # 12 DAP + 6 VTX

    def test_no_piercing_at_reference(self):
        self.assertEqual(self.res["pierce"], [])

    def test_positive_clearance(self):
        # all primitive distances strictly positive at reference
        for key in ("seg_seg", "seg_hex", "hex_hex", "pt_seg", "pt_hex"):
            self.assertGreater(self.res[key][0], 15.0, key)

    def test_hexagon_order_cyclic(self):
        # each hexagon has 6 verts and 6 edges, all sides ~28.87mm
        for hp in self.prim["hex"]:
            self.assertEqual(hp["verts"].shape, (6, 3))
            for i in range(6):
                a, b = hp["edges"][i]
                self.assertAlmostEqual(
                    np.linalg.norm(a - b), 28.867513459481, places=6)


if __name__ == "__main__":
    unittest.main()
