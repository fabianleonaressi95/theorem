import unittest
import numpy as np
from scripts.audits.q6_qat_cap_coherence_selection import A, audit, cap_states
from scripts.audits.q6_qat_response_operator import response_operator

class CapCoherenceSelectionTests(unittest.TestCase):
    def test_max_entropy_cap_density_has_zero_response(self):
        _, rho = cap_states()
        self.assertAlmostEqual(float(np.trace(rho @ response_operator()).real), 0.0, places=12)
    def test_uniform_pure_cap_state_has_nonzero_response(self):
        psi, _ = cap_states()
        self.assertAlmostEqual(float(np.vdot(psi, response_operator() @ psi).real),
                               0.03859380363449162, places=10)
    def test_coherence_interpolation_is_linear_and_positive(self):
        values = [x["response"] for x in audit()["coherence_interpolation"]]
        self.assertTrue(np.allclose(values, np.linspace(0.0, values[-1], 5), atol=1e-11))
        self.assertGreater(values[-1], 0.0)
    def test_both_antipodal_parity_blocks_are_indefinite(self):
        for block in audit()["parity_spectrum"].values():
            self.assertEqual(block, {"positive": 7, "negative": 7, "near_zero": 18})
    def test_cap_support_has_fourteen_vertices(self):
        self.assertEqual(int(np.count_nonzero(A)), 14)

if __name__ == "__main__":
    unittest.main()
