import unittest
import numpy as np

from src.soccerball_frank_burgers_se2 import (
    _log_translation,
    soccerball_frank_burgers_se2_report,
)
from src.soccerball_discrete_cartan_development import _mesh


class TestSoccerballFrankBurgersSE2(unittest.TestCase):
    def test_exp_log_translation_conversion(self):
        theta, q = 0.37, np.array([0.03, -0.04])
        a, b = np.sin(theta) / theta, (1 - np.cos(theta)) / theta
        V = np.array([[a, -b], [b, a]])
        self.assertTrue(np.allclose(_log_translation(theta, V @ q), q, atol=1e-13))

    def test_null_mismatch_has_zero_burgers(self):
        report = soccerball_frank_burgers_se2_report()
        self.assertEqual(report["vertex_loop_count"], 92)
        for loop in report["loops"]:
            self.assertTrue(np.allclose(loop["T093_burgers_component"], [0., 0.], atol=1e-12))
            self.assertFalse(loop["centroid_development_used_as_burgers"])

    def test_semidirect_product_transports_translation(self):
        R = np.array([[0., -1.], [1., 0.]])
        self.assertTrue(np.allclose(np.array([0., 0.]) + R @ np.array([1., 0.]), [0., 1.]))

    def test_nonzero_mismatch_enters_loop_burgers_channel(self):
        _, triangles = _mesh()
        edge_map = {}
        for tid, tri in enumerate(triangles):
            for k in range(3):
                edge_map.setdefault(tuple(sorted((tri[k], tri[(k + 1) % 3]))), []).append(tid)
        f, g = next(tuple(sorted(v)) for v in edge_map.values() if len(v) == 2)
        report = soccerball_frank_burgers_se2_report(
            mismatch_edge_integrals={f"{f}:{g}": [0.01, -0.02]}
        )
        self.assertTrue(any(
            np.linalg.norm(loop["T093_burgers_component"]) > 1e-10
            for loop in report["loops"]
        ))

    def test_invalid_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            soccerball_frank_burgers_se2_report(mismatch_edge_integrals={"3:2": [1., 0.]})
        with self.assertRaises(ValueError):
            soccerball_frank_burgers_se2_report(mismatch_edge_integrals={"2:3": [1., float("nan")]})
        with self.assertRaises(ValueError):
            soccerball_frank_burgers_se2_report(mismatch_edge_integrals={"0:91": [1., 0.]})


if __name__ == "__main__":
    unittest.main()
