import unittest
import numpy as np

from audits.dodeca_icosa_q6_discrete_cartan_action import (
    discrete_cartan_action, coframe_gradient, connection_directional_derivative,
    audit_q6_discrete_cartan_action,
)


class TestDiscreteCartanAction(unittest.TestCase):
    def setUp(self):
        self.face = (0, 1, 2, 3)
        self.faces = [self.face]
        self.e = {
            (0, 1): np.array([1.0, 0.1, 0.0]),
            (1, 2): np.array([0.0, 1.0, 0.2]),
            (2, 3): np.array([-1.0, -0.1, 0.1]),
            (3, 0): np.array([0.0, -1.0, -0.1]),
        }
        self.u = {
            (0, 1): np.eye(3), (1, 2): np.eye(3),
            (2, 3): np.eye(3), (3, 0): np.eye(3),
        }
        for (a, b), value in list(self.e.items()):
            self.u[(b, a)] = self.u[(a, b)].T
        self.e0 = {key: value.copy() for key, value in self.e.items()}

    def test_full_q6_action_is_a5_covariant(self):
        result = audit_q6_discrete_cartan_action()
        self.assertEqual(result["q6_vertices"], 64)
        self.assertEqual(result["q6_edges"], 192)
        self.assertEqual(result["q6_square_faces"], 240)
        self.assertEqual(result["a5_group_order"], 60)
        self.assertLess(result["a5_edge_transport_covariance_residual"], 1e-7)
        self.assertLess(result["a5_face_holonomy_trace_covariance_residual"], 1e-7)
        self.assertLess(result["a5_face_torsion_norm_covariance_residual"], 1e-7)
        self.assertLess(result["a5_edge_coframe_covariance_residual"], 1e-7)
        self.assertTrue(np.isfinite(result["a5_face_torsion_norm_covariance_residual"]))
        self.assertLess(result["maximum_face_holonomy_orthogonality_residual"], 1e-7)
        self.assertTrue(np.isfinite(result["action"]["total"]))
        self.assertGreaterEqual(result["action"]["total"], -1e-10)

    def test_action_and_exact_coframe_gradient(self):
        result = discrete_cartan_action(self.faces, self.e, self.e0, self.u)
        self.assertGreaterEqual(result["total"], -1e-12)
        gradient = coframe_gradient(self.faces, self.e, self.e0, self.u)
        key = (0, 1)
        direction = np.array([0.2, -0.3, 0.4])
        eps = 1e-6
        plus = dict(self.e)
        minus = dict(self.e)
        plus[key] = self.e[key] + eps * direction
        minus[key] = self.e[key] - eps * direction
        fd = (
            discrete_cartan_action(self.faces, plus, self.e0, self.u)["total"]
            - discrete_cartan_action(self.faces, minus, self.e0, self.u)["total"]
        ) / (2 * eps)
        self.assertAlmostEqual(fd, float(np.dot(gradient[key], direction)), places=6)

    def test_reverse_face_uses_transport_derived_coframe(self):
        forward = discrete_cartan_action(self.faces, self.e, self.e0, self.u)
        reverse_face = [(0, 3, 2, 1)]
        reverse = discrete_cartan_action(reverse_face, self.e, self.e0, self.u)
        self.assertAlmostEqual(
            forward["faces"][0]["torsion_norm"],
            reverse["faces"][0]["torsion_norm"],
            places=12,
        )
        self.assertAlmostEqual(
            forward["faces"][0]["holonomy_trace"],
            reverse["faces"][0]["holonomy_trace"],
            places=12,
        )
        gradient = coframe_gradient(reverse_face, self.e, self.e0, self.u)
        key = (3, 0)
        direction = np.array([0.3, 0.1, -0.2])
        eps = 1e-6
        plus, minus = dict(self.e), dict(self.e)
        plus[key] = self.e[key] + eps * direction
        minus[key] = self.e[key] - eps * direction
        fd = (
            discrete_cartan_action(reverse_face, plus, self.e0, self.u)["total"]
            - discrete_cartan_action(reverse_face, minus, self.e0, self.u)["total"]
        ) / (2 * eps)
        self.assertAlmostEqual(fd, float(np.dot(gradient[key], direction)), places=6)

    def test_local_orthogonal_gauge_covariance(self):
        gauges = {
            0: np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]]),
            1: np.diag([-1., 1., 1.]),
            2: np.eye(3),
            3: np.array([[1., 0., 0.], [0., 0., -1.], [0., 1., 0.]]),
        }
        eg, e0g, ug = {}, {}, {}
        for (a, b), value in self.e.items():
            eg[(a, b)] = gauges[a] @ value
            e0g[(a, b)] = gauges[a] @ self.e0[(a, b)]
        for (a, b), value in self.u.items():
            ug[(a, b)] = gauges[b] @ value @ gauges[a].T
        base = discrete_cartan_action(self.faces, self.e, self.e0, self.u)
        transformed = discrete_cartan_action(self.faces, eg, e0g, ug)
        self.assertAlmostEqual(base["total"], transformed["total"], places=12)
        self.assertAlmostEqual(base["torsion"], transformed["torsion"], places=12)
        self.assertAlmostEqual(base["curvature"], transformed["curvature"], places=12)

    def test_connection_directional_variation_is_finite(self):
        generator = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 0.]])
        derivative = connection_directional_derivative(
            self.faces, self.e, self.e0, self.u, (0, 1), generator
        )
        self.assertTrue(np.isfinite(derivative))


if __name__ == "__main__":
    unittest.main()
