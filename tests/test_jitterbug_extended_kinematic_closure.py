#!/usr/bin/env python3
"""Tests for the Extended Jitterbug kinematic closure system."""
import unittest

import numpy as np

from scripts.audit_jitterbug_extended_kinematic_closure import (
    BODY_JOINTS, DAP, HEX, JOINTS, N_BODIES, N_JOINTS, N_VAR, REF_SUPPORT,
    SUPPORT_KEYS, VTX, VC,
    check_dap_joints, dihedral_stats, min_landmark_distance, phi,
    phi_fd_jacobian, rank_svd, similarity_metrics, support_landmarks,
    unpack,
)


class TestAssembly(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(N_BODIES, 50)
        self.assertEqual(N_JOINTS, 72)
        self.assertEqual(N_VAR, 294)
        self.assertEqual(len(JOINTS), 72)
        self.assertEqual(len(phi(np.zeros(N_VAR))), 432)

    def test_body_incidence(self):
        # every body must carry joints; HEX 6, DAP 2, VC 2, VTX 4
        for i in range(8):
            self.assertEqual(len(BODY_JOINTS[i]), 6)
        for i in range(8, 20):
            self.assertEqual(len(BODY_JOINTS[i]), 2)
        for i in range(20, 44):
            self.assertEqual(len(BODY_JOINTS[i]), 2)
        for i in range(44, 50):
            self.assertEqual(len(BODY_JOINTS[i]), 4)
        total = sum(len(v) for v in BODY_JOINTS.values())
        self.assertEqual(total, 2 * N_JOINTS)


class TestReferenceConfiguration(unittest.TestCase):
    def test_residual_zero(self):
        q = np.zeros(N_VAR)
        self.assertAlmostEqual(np.linalg.norm(phi(q)), 0.0, places=9)

    def test_rank_293_nullity_1(self):
        q = np.zeros(N_VAR)
        J, _ = phi_fd_jacobian(q, h=1e-6)
        r, s = rank_svd(J)
        self.assertEqual(r, 293)
        self.assertEqual(N_VAR - r, 1)
        # reproduce dossier spectral gap: s_min ~ 1e-14, s_293 ~ 0.00995
        self.assertLess(s[-1], 1e-10)
        self.assertAlmostEqual(s[-2], 0.009951, delta=1e-3)


class TestDapAudit(unittest.TestCase):
    def test_all_pairs_ok(self):
        d = check_dap_joints()
        self.assertEqual(d["n_dap"], 12)
        self.assertTrue(d["all_pairs_ok"])
        self.assertTrue(d["distinct_points"])
        self.assertLess(d["max_plane_dev"], 1e-9)


class TestObservables(unittest.TestCase):
    def test_reference_observables(self):
        poses = unpack(np.zeros(N_VAR))
        dmin = min_landmark_distance(poses)
        self.assertGreater(dmin, 20.0)  # ~23.57 mm expected
        dmin_dih, dmax_dih, dmean = dihedral_stats(poses)
        # reference: adjacent face normals angle arccos(1/3)=70.53 deg
        self.assertAlmostEqual(dmean, 70.5288, delta=0.01)


class TestSupportLandmarks(unittest.TestCase):
    def test_counts_and_reference(self):
        self.assertEqual(len(SUPPORT_KEYS), 42)  # 12 M + 24 C + 6 V
        poses = unpack(np.zeros(N_VAR))
        X = support_landmarks(poses)
        self.assertEqual(X.shape, (42, 3))
        np.testing.assert_allclose(X, REF_SUPPORT, atol=1e-12)
        # vertices recover octahedron radius r = 100/sqrt(2)
        r = 100.0 / np.sqrt(2.0)
        for i in range(6):
            np.testing.assert_allclose(
                np.linalg.norm(X[36 + i]), r, atol=1e-9)


class TestSimilarityMetrics(unittest.TestCase):
    def test_identity_is_exact(self):
        m = similarity_metrics(REF_SUPPORT, REF_SUPPORT)
        self.assertAlmostEqual(m["lambda"], 1.0, places=12)
        self.assertAlmostEqual(m["rms"], 0.0, places=12)
        self.assertAlmostEqual(m["max"], 0.0, places=12)
        self.assertAlmostEqual(m["proc_res"], 0.0, places=12)
        self.assertGreater(m["proc_det"], 0.0)

    def test_exact_homothety(self):
        # scale 1.1 + rotation + translation must give lambda=1.1, rms=0
        th = 0.7
        k = np.array([1.0, 2.0, 3.0])
        k /= np.linalg.norm(k)
        K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]],
                      [-k[1], k[0], 0]])
        R = np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * (K @ K)
        X1 = 5.0 + 1.1 * (REF_SUPPORT @ R)
        m = similarity_metrics(REF_SUPPORT, X1)
        self.assertAlmostEqual(m["lambda"], 1.1, places=10)
        self.assertAlmostEqual(m["rms"], 0.0, places=10)
        self.assertAlmostEqual(m["proc_scale"], 1.1, places=8)
        self.assertAlmostEqual(m["proc_res"], 0.0, places=8)
        self.assertAlmostEqual(m["proc_det"], 1.0, places=8)

    def test_nonuniform_deformation_detected(self):
        rng = np.random.default_rng(0)
        th = 0.3
        X1 = 1.05 * REF_SUPPORT + rng.normal(0, 0.05, REF_SUPPORT.shape)
        m = similarity_metrics(REF_SUPPORT, X1)
        self.assertGreater(m["rms"], 1e-4)
        self.assertGreater(m["max"], 1e-3)


if __name__ == "__main__":
    unittest.main()
