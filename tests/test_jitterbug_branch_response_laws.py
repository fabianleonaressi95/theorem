#!/usr/bin/env python3
"""Tests for the Jitterbug branch response-laws analysis (T171 + M1-M4)."""
import unittest

import numpy as np

from scripts.audit_jitterbug_branch_response_laws import (
    barycentric_law_check, face_covariance_spectra, face_index_lists,
    landmark_covariance, log_partition_check, module2, softmax_weights,
    strain_vs_vertex_scale, support_series,
)
from scripts.audit_jitterbug_extended_kinematic_closure import (
    N_VAR, REF_SUPPORT, unpack,
)


class TestT171Law(unittest.TestCase):
    def test_softmax_normalized(self):
        a = np.array([1.0, 2.0, 3.0, 4.0])
        phi = np.array([0.1, -0.2, 0.5, 0.0])
        p = softmax_weights(a, phi, 0.7)
        self.assertAlmostEqual(p.sum(), 1.0, places=14)
        self.assertTrue(np.all(p > 0))

    def test_barycentric_law_affine_exact(self):
        # dc/dtau = Sigma g for affine potential (theorem, FD-checked)
        X = REF_SUPPORT
        rng = np.random.default_rng(3)
        g = rng.normal(0, 1, 3)
        phi = X @ g
        r = barycentric_law_check(X, np.ones(len(X)), phi, 0.4)
        self.assertLess(r["err_affine"], 1e-5)

    def test_barycentric_law_general(self):
        # dc/dtau = Cov_p(v,phi) for a non-affine potential
        X = REF_SUPPORT
        rng = np.random.default_rng(4)
        phi = np.linalg.norm(X, axis=1) ** 2 + rng.normal(0, 0.5, len(X))
        r = barycentric_law_check(X, np.ones(len(X)), phi, 0.2)
        self.assertLess(r["err_general"], 1e-3)

    def test_log_partition_gradient_hessian(self):
        X = REF_SUPPORT
        a = np.ones(len(X))
        r = log_partition_check(X, a, np.array([0.001, -0.002, 0.0015]))
        self.assertLess(r["grad_err"], 1e-6)
        self.assertGreater(r["eig_min"], 0.0)  # covariance PSD -> convex

    def test_op_norm_bound(self):
        # ||Sigma||_op <= D^2/4 (property D of T171)
        X = REF_SUPPORT
        _, Sig = landmark_covariance(X)
        D = np.linalg.norm(X[:, None] - X[None], axis=-1).max()
        self.assertLessEqual(np.linalg.eigvalsh(Sig)[-1], D ** 2 / 4 + 1e-9)


class TestGeometryHelpers(unittest.TestCase):
    def test_face_index_lists(self):
        fidx = face_index_lists()
        self.assertEqual(len(fidx), 8)
        for idx in fidx:
            self.assertEqual(len(idx), 6)
        # all 24 C keys + 12 M keys used exactly twice (M shared by 2 faces)
        flat = [k for idx in fidx for k in idx]
        self.assertEqual(len(flat), 48)

    def test_support_series_reference(self):
        Xs = support_series([np.zeros(N_VAR)])
        self.assertEqual(Xs.shape, (1, 42, 3))
        np.testing.assert_allclose(Xs[0], REF_SUPPORT, atol=1e-9)


class TestStrainAndGK(unittest.TestCase):
    def test_strain_zero_for_scaled_copy(self):
        # X1 = lam * X0 (pure scale, no rotation needed for distances)
        X0 = REF_SUPPORT
        X1 = 1.02 * X0
        e, _ = strain_vs_vertex_scale(X0, X1, 1.02)
        self.assertLess(np.abs(e).max(), 1e-12)

    def test_strain_detects_nonuniform(self):
        rng = np.random.default_rng(0)
        X0 = REF_SUPPORT
        X1 = 1.01 * X0 + rng.normal(0, 0.02, X0.shape)
        e, _ = strain_vs_vertex_scale(X0, X1, 1.01)
        self.assertGreater(np.abs(e).max(), 1e-3)

    def test_gk_correlator_shape(self):
        rng = np.random.default_rng(1)
        strains = rng.normal(0, 1e-3, (10, 20))
        arcs = np.linspace(0, 1, 10)
        out = module2(strains, arcs)
        self.assertEqual(len(out["C"]), 10)
        self.assertAlmostEqual(out["C"][0],
                               float(np.mean(np.sum(
                                   (strains - strains.mean(0)) ** 2,
                                   axis=1))), places=10)


if __name__ == "__main__":
    unittest.main()
