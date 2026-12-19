import unittest
import numpy as np

from src.soccerball_affine_development import affine_development


class TestCovariantAffineDevelopment(unittest.TestCase):
    def test_trivial_connection_recovers_endpoint_displacement(self):
        t = np.linspace(0.0, 1.0, 101)
        c = np.column_stack((t**2, 2.0*t - 1.0, np.sin(t)))
        A = np.zeros((len(t), 3, 3))
        b = np.zeros((len(t), 3))
        result = affine_development(t, c, A, b)
        np.testing.assert_allclose(
            result["developed_displacement"], c[-1] - c[0], atol=1e-12
        )
        np.testing.assert_allclose(result["endpoint_parallel_transport"], np.eye(3), atol=1e-12)

    def test_affine_translation_part(self):
        t = np.linspace(0.0, 2.0, 101)
        c = np.repeat([[1.0, -2.0]], len(t), axis=0)
        A = np.zeros((len(t), 2, 2))
        b = np.repeat([[0.5, 1.25]], len(t), axis=0)
        result = affine_development(t, c, A, b)
        np.testing.assert_allclose(result["developed_displacement"], 2.0*b[0], atol=1e-12)

    def test_constant_linear_connection_and_constant_point(self):
        t = np.linspace(0.0, 0.5, 501)
        c0 = np.array([1.0, 0.0])
        c = np.repeat(c0[None, :], len(t), axis=0)
        J = np.array([[0.0, -1.0], [1.0, 0.0]])
        A = np.repeat((0.3*J)[None, :, :], len(t), axis=0)
        b = np.zeros((len(t), 2))
        result = affine_development(t, c, A, b)
        # For constant A and c, U^{-1} A c = exp(A t) A c.
        expected = (np.array([[np.cos(0.15), -np.sin(0.15)],
                              [np.sin(0.15),  np.cos(0.15)]]) - np.eye(2)) @ c0
        np.testing.assert_allclose(result["developed_displacement"], expected, atol=2e-6)

    def test_rejects_nonmonotone_path(self):
        with self.assertRaises(ValueError):
            affine_development([0, 1, 0.5], np.zeros((3, 2)),
                               np.zeros((3, 2, 2)), np.zeros((3, 2)))


if __name__ == "__main__":
    unittest.main()
