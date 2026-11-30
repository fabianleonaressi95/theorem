import unittest

import numpy as np

from audits.mixed_frame_cartan import (
    cartan_torsion, coframe_matrix, ehresmann_curvature,
    exterior_derivative_coframe, transform_connection, transform_curvature,
)


def frame(z):
    x0, x1, y0, y1 = z
    return np.array([[1.0, 0.0], [0.0, np.exp(x0)]])


def connection(z):
    x0, x1, y0, y1 = z
    return np.array([
        [0.0, 0.0],
        [x0 * y0, 0.3 * x0 * y1],
    ])


def fibre_change(z):
    x0, x1, y0, y1 = z
    return np.array([y0 + x0 * y1, y1 + x1 * y0])


def inverse_fibre_change(z_prime):
    """Return old (x,y) coordinates for the supplied (x,y') coordinates."""
    x0, x1, yp0, yp1 = z_prime
    fibre_jacobian = np.array([[1.0, x0], [x1, 1.0]])
    y0, y1 = np.linalg.solve(fibre_jacobian, np.array([yp0, yp1]))
    return np.array([x0, x1, y0, y1])


class MixedFrameEhresmannCartanTests(unittest.TestCase):
    def setUp(self):
        self.z = np.array([0.2, 0.1, 0.3, -0.2])

    def test_nonholonomic_frame_structure_coefficients_enter_curvature(self):
        F, C = ehresmann_curvature(frame, connection, self.z, 2, 2)
        self.assertAlmostEqual(C[1, 0, 1], 1.0, places=7)
        self.assertTrue(np.allclose(F[0, 1], -F[1, 0], atol=1e-9))
        self.assertGreater(np.linalg.norm(F[0, 1]), 1e-3)

    def test_fibre_coordinate_change_transforms_A_and_F_covariantly(self):
        F, _ = ehresmann_curvature(frame, connection, self.z, 2, 2)
        Aprime, Jf = transform_connection(
            frame, connection, fibre_change, self.z, 2, 2
        )

        # The transformed coefficients A'(x,y') must be differentiated in
        # the NEW fibre coordinates. Evaluating A'(x,f(x,y)) as a function
        # of the old y coordinates gives the wrong partial_y derivatives.
        def transformed_A(z_prime):
            z_old = inverse_fibre_change(z_prime)
            return transform_connection(
                frame, connection, fibre_change, z_old, 2, 2
            )[0]

        z_prime = np.r_[self.z[:2], fibre_change(self.z)]
        Fprime, _ = ehresmann_curvature(frame, transformed_A, z_prime, 2, 2)
        expected = transform_curvature(F, Jf)
        self.assertLess(np.max(np.abs(Fprime - expected)), 1e-5)
        self.assertEqual(Aprime.shape, (2, 2))

    def test_flat_constant_mixed_coframe_has_zero_torsion(self):
        def Eflat(z):
            e = np.eye(2)
            phi = np.eye(2)
            A = np.array([[0.2, -0.1], [0.3, 0.4]])
            return coframe_matrix(e, phi, A)

        T = cartan_torsion(Eflat, self.z)
        self.assertLess(np.max(np.abs(T)), 1e-9)

    def test_full_coframe_retains_e_phi_and_A_derivatives(self):
        def E(z):
            x0, x1, y0, y1 = z
            e = np.array([
                [np.exp(0.2 * x0), 0.1 * x1],
                [0.0, np.exp(-0.1 * x0)],
            ])
            phi = np.array([
                [np.exp(0.1 * y0), 0.05 * y1],
                [0.02 * y0, np.exp(0.1 * y1)],
            ])
            A = np.array([
                [0.1 * x1 * y0, 0.2 * x0 * y1],
                [0.15 * x0 * y1, -0.1 * x1 * y0],
            ])
            return coframe_matrix(e, phi, A)

        dE = exterior_derivative_coframe(E, self.z, step=2e-6)
        T = cartan_torsion(E, self.z, step=2e-6)
        self.assertTrue(np.allclose(dE, -np.swapaxes(dE, 1, 2), atol=1e-12))
        self.assertTrue(np.allclose(T, dE, atol=1e-12))
        self.assertGreater(np.linalg.norm(T), 1e-3)

    def test_spin_connection_contribution_is_added_with_cartan_sign(self):
        def E(z):
            return np.eye(4)

        omega0 = np.zeros((4, 4, 4))
        # omega[M, A, B] = omega^A_{B M}; each omega[M] is
        # antisymmetric in its frame indices. Put the two components on
        # their corresponding coordinate directions.
        omega0[0, 0, 1] = 0.25
        omega0[0, 1, 0] = -0.25
        omega0[1, 1, 0] = 0.25
        omega0[1, 0, 1] = -0.25

        def omega(z):
            return omega0

        T = cartan_torsion(E, self.z, omega_fn=omega)
        self.assertAlmostEqual(T[0, 0, 1], 0.25, places=12)
        self.assertAlmostEqual(T[1, 0, 1], -0.25, places=12)


if __name__ == "__main__":
    unittest.main()
