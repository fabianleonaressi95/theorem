import unittest
import numpy as np

from audits.jitterbug_near_diagonal_quadrature import (
    ridge_regularized_segment_pair_integral,
)


class TestJitterbugRidgeCoordinateQuadrature(unittest.TestCase):
    def test_exact_parallel_pair_matches_closed_form(self):
        length, offset, core = 1.0, 1.0e-4, 2.0e-4
        rho = np.sqrt(offset * offset + core * core)
        expected = (2.0 * length * np.arcsinh(length / rho)
                    - 2.0 * (np.hypot(length, rho) - rho))
        value = ridge_regularized_segment_pair_integral(
            [0, 0, 0], [length, 0, 0],
            [0, offset, 0], [length, offset, 0], core, rtol=1e-12,
        )
        self.assertAlmostEqual(value, expected, delta=2e-11)

    def test_near_parallel_pair_matches_independent_high_order_reference(self):
        angle, core = 0.01, 2.0e-4
        p0, p1 = np.array([0., 0., 0.]), np.array([1., 0., 0.])
        q0 = np.array([0., 1.0e-4, 0.])
        q1 = np.array([np.cos(angle), 1.0e-4 + np.sin(angle), 0.])
        value = ridge_regularized_segment_pair_integral(
            p0, p1, q0, q1, core, rtol=1e-10,
        )

        # Independent one-dimensional reference: analytic longitudinal
        # integration, but a single unsplit 2048-point Gauss rule in t.
        nodes, weights = np.polynomial.legendre.leggauss(2048)
        t = 0.5 * (nodes + 1.0)
        axis = p1 - p0
        offset = p0 - q0
        v = q1 - q0
        vpar = float(v @ axis)
        vperp = v - vpar * axis
        bperp = offset - float(offset @ axis) * axis
        transverse = bperp[None, :] - t[:, None] * vperp[None, :]
        rho = np.sqrt(core**2 + np.einsum("ij,ij->i", transverse, transverse))
        xlo = float(offset @ axis) - vpar * t
        xhi = xlo + 1.0
        integrand = (np.arcsinh(xhi / rho) - np.arcsinh(xlo / rho))
        reference = float((axis @ v) * 0.5 * np.dot(weights, integrand))
        self.assertAlmostEqual(value, reference, delta=2e-9)

    def test_reciprocity_and_orientation_reversal(self):
        p0, p1 = [0, 0, 0], [1, 0, 0]
        q0, q1 = [0, 1e-4, 0], [np.cos(0.01), 1e-4 + np.sin(0.01), 0]
        pq = ridge_regularized_segment_pair_integral(p0, p1, q0, q1, 2e-4)
        qp = ridge_regularized_segment_pair_integral(q0, q1, p0, p1, 2e-4)
        reverse = ridge_regularized_segment_pair_integral(p1, p0, q0, q1, 2e-4)
        self.assertAlmostEqual(pq, qp, delta=2e-9 * abs(pq))
        self.assertAlmostEqual(pq, -reverse, delta=2e-9 * abs(pq))


if __name__ == "__main__":
    unittest.main()
