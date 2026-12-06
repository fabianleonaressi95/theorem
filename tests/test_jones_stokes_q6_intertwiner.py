"""Regression tests for the Jones-Stokes-Q6 intertwiner audit."""
import unittest

import numpy as np

from scripts.audit_jones_stokes_q6_intertwiner import (
    EPS, I3, I6, SX, TAU, check_actions, check_candidate_map,
    check_d6, check_explicit_d6_antiunitary, check_modified_involution,
    check_no_intertwiner, check_projective, check_q6_real_forms,
    check_real_forms, check_stokes_antipode, check_su2,
    d6_generators, sigma0, su2, theta,
)


class TestBasicActions(unittest.TestCase):
    def test_theta_properties(self):
        r = check_actions()
        for k in ("theta_sq_minus_I", "theta_antiunitary",
                  "theta_antilinear", "tau_sq_I", "tau_selfadjoint",
                  "tau_unitary", "tau_eigs_pm1"):
            self.assertAlmostEqual(r[k], 0.0, places=9, msg=k)

    def test_theta_squared_minus_identity_explicit(self):
        u = np.array([0.3 + 0.4j, -0.5 + 0.2j])
        self.assertTrue(np.allclose(theta(theta(u)), -u))


class TestNoIntertwiner(unittest.TestCase):
    def test_intertwiner_space_trivial(self):
        r = check_no_intertwiner()
        self.assertEqual(r["nullity"], 0)
        self.assertTrue(r["only_trivial_intertwiner"])

    def test_projective_impossible(self):
        self.assertIn("IMPOSSIBLE", check_projective()["projective_intertwiner"])

    def test_candidate_map_fails(self):
        r = check_candidate_map()
        self.assertFalse(r["intertwines"])
        self.assertAlmostEqual(r["residual"], 2.0)


class TestSU2(unittest.TestCase):
    def test_phi_equivariant(self):
        r = check_su2()
        self.assertAlmostEqual(r["phi_su2_equivariant"], 0.0, places=9)
        self.assertAlmostEqual(r["T_equivariant_under_rhobar"], 0.0, places=9)


class TestD6Channel(unittest.TestCase):
    def test_r3_is_tau(self):
        r, s = d6_generators()
        self.assertTrue(np.allclose(np.linalg.matrix_power(r, 3), TAU))

    def test_commutant(self):
        r = check_d6()
        self.assertAlmostEqual(r["commutant_complex_dim"], 4.0)
        self.assertAlmostEqual(r["r3_equals_tau"], 0.0)

    def test_commutant_exact_certificate(self):
        """Exact rational certificate: dim_C commutant = 4, commutative."""
        sympy = __import__("sympy")
        sp = sympy
        c3 = sp.zeros(3)
        f3 = sp.zeros(3)
        for j in range(3):
            c3[(j + 1) % 3, j] = 1
            f3[(-j) % 3, j] = 1
        z = sp.zeros(3)
        r = sp.Matrix.vstack(sp.Matrix.hstack(z, c3 * c3),
                             sp.Matrix.hstack(c3.T, z))
        s = sp.Matrix.vstack(sp.Matrix.hstack(f3, z),
                             sp.Matrix.hstack(z, f3))
        I6s = sp.eye(6)

        def comm_eqs(g):
            return sp.kronecker_product(g.T, I6s) - \
                sp.kronecker_product(I6s, g)

        ns = comm_eqs(r).col_join(comm_eqs(s)).nullspace()
        self.assertEqual(len(ns), 4)
        B = [sp.Matrix(6, 6, lambda p, q, v=v: v[6 * q + p]) for v in ns]
        for A in B:
            self.assertTrue(A * r == r * A and A * s == s * A)
        for i in range(4):
            for j in range(4):
                self.assertTrue(B[i] * B[j] == B[j] * B[i])

    def test_no_d6_antiunitary_complex_structure(self):
        r = check_explicit_d6_antiunitary()
        self.assertEqual(r["commutant_dim"], 4)
        self.assertLess(r["commutant_commutator_residual"], 1e-9)
        self.assertGreater(r["min_eigval_AAbar_over_samples"], -1e-8)


class TestModifiedInvolution(unittest.TestCase):
    def test_sigma0_properties(self):
        r = check_modified_involution()
        self.assertAlmostEqual(r["sigma0_sq_minus_I6"], 0.0, places=9)
        self.assertAlmostEqual(r["W_intertwiner_residual"], 0.0, places=9)
        self.assertTrue(r["W_intertwiner"])
        self.assertAlmostEqual(r["sigma0_su2_rho_residual"], 0.0, places=9)
        # Sigma0 must NOT commute with the D6 rotation or tau
        self.assertGreater(r["sigma0_comm_r"], 1.0)
        self.assertGreater(r["sigma0_comm_tau"], 1.0)
        # but it DOES commute with the reflection s
        self.assertAlmostEqual(r["sigma0_comm_s"], 0.0, places=9)


class TestRealForms(unittest.TestCase):
    def test_real_form_residuals(self):
        r = check_real_forms()
        self.assertAlmostEqual(r["su2_theta_residual"], 0.0, places=9)
        self.assertAlmostEqual(r["sl2r_K_residual"], 0.0, places=9)
        self.assertAlmostEqual(r["su11_isigmaxK_residual"], 0.0, places=9)
        self.assertTrue(r["M_su11_equals_isigmax"])


class TestQ6RealForms(unittest.TestCase):
    def test_q6_dichotomy(self):
        r = check_q6_real_forms()
        self.assertAlmostEqual(r["theta_i_sq"], 0.0, places=9)
        self.assertGreater(r["theta_i_L_residual"], 1.0)   # not a symmetry
        self.assertAlmostEqual(r["theta6_sq"], 0.0, places=9)
        self.assertAlmostEqual(r["theta6_mirror_residual"], 0.0, places=9)
        self.assertTrue(r["M6_unitary_mirror"])
        self.assertAlmostEqual(r["sigma_quat_sq"], 0.0, places=9)
        self.assertAlmostEqual(r["sigma_quat_comm_tau"], 0.0, places=9)
        self.assertAlmostEqual(r["sigma_real_sq"], 0.0, places=9)
        self.assertAlmostEqual(r["sigma_real_comm_tau"], 0.0, places=9)
        self.assertAlmostEqual(r["sigma_real_mirror_residual"], 0.0,
                               places=9)

    def test_stokes_antipode(self):
        r = check_stokes_antipode()
        self.assertAlmostEqual(r["max_stokes_flip_residual"], 0.0,
                               places=9)


if __name__ == "__main__":
    unittest.main()
