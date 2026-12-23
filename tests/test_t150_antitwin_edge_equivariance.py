import unittest
import numpy as np

from scripts.audit_t150_antitwin_edge_equivariance import audit_map


class T150EdgeEquivarianceTests(unittest.TestCase):
    def test_xor_maps_preserve_q6_edges(self):
        edges = []
        for g in range(64):
            for d in range(6):
                h = g ^ (1 << d)
                if g < h:
                    edges.append((g, h, d))
        edges = np.asarray(edges, dtype=int)
        self.assertEqual(edges.shape, (192, 3))
        for mask in (7, 63):
            mapped = {(int(g ^ mask), int(h ^ mask)) for g, h, _ in edges}
            self.assertEqual(len(mapped), 192)
            self.assertTrue(all((h ^ g).bit_count() == 1 for g, h in mapped))

    def test_identity_connection_is_equivariant_for_both_maps(self):
        edges = []
        for g in range(64):
            for d in range(6):
                h = g ^ (1 << d)
                if g < h:
                    edges.append((g, h, d))
        edges = np.asarray(edges, dtype=int)
        r = np.repeat(np.eye(3)[None, :, :], 192, axis=0)
        u = np.repeat(np.eye(2, dtype=complex)[None, :, :], 192, axis=0)
        for mask in (7, 63):
            result = audit_map(edges, r, u, mask)
            self.assertLess(result["SO3_identity_fibre_max_frobenius_residual"], 1e-12)
            self.assertLess(result["SU2_identity_fibre_projective_max_frobenius_residual"], 1e-12)


if __name__ == "__main__":
    unittest.main()

import unittest
import numpy as np

from scripts.audit_t150_complement_gauge_obstruction import (
    compare_connection_traces,
    fundamental_cycles,
)


def q6_edges():
    edges = []
    for g in range(64):
        for d in range(6):
            h = g ^ (1 << d)
            if g < h:
                edges.append((g, h, d))
    return np.asarray(edges, dtype=int)


def axis_rotation(axis, theta):
    axis = np.asarray(axis, dtype=float)
    axis = axis / np.linalg.norm(axis)
    x, y, z = axis
    k = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]], dtype=float)
    return np.eye(3) + np.sin(theta) * k + (1 - np.cos(theta)) * (k @ k)


class T150ComplementGaugeObstructionTests(unittest.TestCase):
    def test_fundamental_cycle_rank_is_129(self):
        cycles = fundamental_cycles(q6_edges())
        self.assertEqual(len(cycles), 129)
        self.assertTrue(all(c[0] == 0 and c[-1] == 0 for c in cycles))

    def test_cycle_traces_are_invariant_under_vertex_gauge(self):
        edges = q6_edges()
        identity = np.repeat(np.eye(3)[None, :, :], len(edges), axis=0)
        axes = ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 2, 3])
        gauges = [axis_rotation(axes[g % 4], 0.013 * g) for g in range(64)]
        transformed = np.asarray([
            gauges[g] @ gauges[h].T for g, h, _ in edges
        ])
        result = compare_connection_traces(edges, identity, transformed, spin=False)
        self.assertEqual(result["fundamental_cycle_count"], 129)
        self.assertLess(result["direct_trace_max_residual"], 1e-10)
        self.assertFalse(result["SO3_or_SU2_direct_gauge_equivalence_ruled_out"])

    def test_cycle_trace_detects_a_curvature_obstruction(self):
        edges = q6_edges()
        identity = np.repeat(np.eye(3)[None, :, :], len(edges), axis=0)
        changed = identity.copy()
        changed[0] = axis_rotation([1, 2, 3], 0.37)
        result = compare_connection_traces(edges, identity, changed, spin=False)
        self.assertGreater(result["direct_trace_max_residual"], 1e-6)
        self.assertTrue(result["SO3_or_SU2_direct_gauge_equivalence_ruled_out"])


if __name__ == "__main__":
    unittest.main()
