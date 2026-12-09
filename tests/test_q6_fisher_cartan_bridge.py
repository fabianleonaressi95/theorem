import unittest

import numpy as np

from audits.q6_fisher_cartan_bridge import (
    DEFAULT_THETA,
    FISHER_BASELINE,
    _face_cartan_invariants,
    exponential_family,
    fisher_cartan_bridge_audit,
)
from scripts.audit_q6_lorentzian_sl2c_cartan import (
    build_lorentzian_links,
    lorentz_vector_representation,
    random_sl2c_gauges,
)


class Q6FisherCartanBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.geometry = build_lorentzian_links()
        cls.report = fisher_cartan_bridge_audit()

    def test_uniform_exponential_family_recovers_exact_q6_fisher_baseline(self):
        probabilities, scores, fisher = exponential_family(
            self.geometry["coordinates"], np.zeros(4)
        )
        self.assertAlmostEqual(float(probabilities.sum()), 1.0, places=14)
        self.assertTrue(np.allclose(probabilities, np.full(64, 1.0 / 64.0), atol=1e-14))
        self.assertTrue(np.allclose(fisher, FISHER_BASELINE, atol=1e-12))
        self.assertTrue(np.allclose(scores.mean(axis=0), 0.0, atol=1e-14))

    def test_nonzero_tilt_has_full_rank_positive_fisher_metric(self):
        probabilities, _, fisher = exponential_family(
            self.geometry["coordinates"], DEFAULT_THETA
        )
        self.assertAlmostEqual(float(probabilities.sum()), 1.0, places=14)
        self.assertGreater(float(probabilities.min()), 0.0)
        self.assertTrue(np.allclose(fisher, fisher.T, atol=1e-13))
        self.assertGreater(float(np.linalg.eigvalsh(fisher).min()), 1e-12)
        self.assertEqual(int(np.linalg.matrix_rank(fisher, tol=1e-11)), 4)

    def test_face_cartan_diagnostics_are_lorentz_gauge_invariant(self):
        baseline = _face_cartan_invariants(self.geometry)
        gauges = random_sl2c_gauges()
        gauge_vectors = [lorentz_vector_representation(g) for g in gauges]
        transformed = {**self.geometry, "links": {}, "coframes": {}}
        for (g, h), link in self.geometry["links"].items():
            transformed["links"][(g, h)] = (
                gauge_vectors[h] @ link @ np.linalg.inv(gauge_vectors[g])
            )
            transformed["coframes"][(g, h)] = (
                gauge_vectors[g] @ self.geometry["coframes"][(g, h)]
            )
        gauged = _face_cartan_invariants(transformed)
        self.assertTrue(np.allclose(
            baseline["face_holonomy_trace_defect"],
            gauged["face_holonomy_trace_defect"], atol=2e-9,
        ))
        self.assertTrue(np.allclose(
            baseline["face_torsion_minkowski_square"],
            gauged["face_torsion_minkowski_square"], atol=2e-8,
        ))

    def test_fisher_cartan_response_matches_finite_difference_and_keeps_limits(self):
        report = self.report
        self.assertTrue(report["all_checks_pass"])
        self.assertTrue(report["carrier"]["raw_4_complex_is_branched"])
        self.assertEqual(report["statistical_model"]["fisher_rank"], 4)
        self.assertLess(
            report["fisher_cartan_coupling"][
                "maximum_analytic_vs_finite_difference_residual"
            ],
            2e-8,
        )
        self.assertTrue(any("no Kruskal extension" in item for item in report["limits"]))


if __name__ == "__main__":
    unittest.main()
