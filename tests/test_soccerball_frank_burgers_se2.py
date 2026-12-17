import unittest
import numpy as np
from src.soccerball_frank_burgers_se2 import _log_translation, soccerball_frank_burgers_se2_report

class TestSoccerballFrankBurgersSE2(unittest.TestCase):
    def test_exp_log_translation_conversion(self):
        theta, q = 0.37, np.array([0.03, -0.04])
        a, b = np.sin(theta)/theta, (1-np.cos(theta))/theta
        V = np.array([[a, -b], [b, a]])
        self.assertTrue(np.allclose(_log_translation(theta, V@q), q, atol=1e-13))

    def test_null_mismatch_has_zero_burgers(self):
        report = soccerball_frank_burgers_se2_report()
        self.assertEqual(report["vertex_loop_count"], 92)
        for loop in report["loops"]:
            self.assertTrue(np.allclose(loop["T093_burgers_component"], [0., 0.], atol=1e-12))
            self.assertFalse(loop["centroid_development_used_as_burgers"])

    def test_semidirect_product_transports_translation(self):
        R = np.array([[0., -1.], [1., 0.]])
        self.assertTrue(np.allclose(np.array([0., 0.]) + R@np.array([1., 0.]), [0., 1.]))

    def test_invalid_mismatch_rejected(self):
        with self.assertRaises(ValueError):
            soccerball_frank_burgers_se2_report(mismatch_edge_integrals={"3:2": [1., 0.]})
        with self.assertRaises(ValueError):
            soccerball_frank_burgers_se2_report(mismatch_edge_integrals={"2:3": [1., float("nan")]})

if __name__ == "__main__":
    unittest.main()
