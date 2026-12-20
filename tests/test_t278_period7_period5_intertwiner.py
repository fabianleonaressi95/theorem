import unittest

import numpy as np

from audits.t278_period7_period5_intertwiner import audit, period7_phase


class T278Period7Period5IntertwinerTests(unittest.TestCase):
    def test_period7_generator_is_skew_and_phase_has_simple_spectrum(self):
        _a7, c7, u7 = period7_phase()
        self.assertTrue(np.allclose(c7.T, -c7, atol=1e-12))
        eig = np.linalg.eigvals(u7)
        self.assertGreater(
            min(abs(eig[i] - eig[j]) for i in range(7) for j in range(i)),
            1e-6,
        )

    def test_only_the_trivial_phase_is_shared(self):
        result = audit()
        sectors = result["period5"]["sectors"]
        self.assertEqual(
            [s["intertwiner_space_dimension_numeric"] for s in sectors],
            [0, 72, 174],
        )
        self.assertEqual([s["max_intertwiner_rank"] for s in sectors],
                         [0, 1, 1])

    def test_q5_zero_mode_multiplicities(self):
        result = audit()
        self.assertEqual(
            [s["zero_eigenvalue_multiplicity"]
             for s in result["period5"]["sectors"]],
            [0, 72, 174],
        )

    def test_no_geometric_order_seven_in_q6_automorphism_group(self):
        result = audit()["geometric_obstruction"]
        self.assertEqual(result["cube_automorphism_group_order"], 46080)
        self.assertFalse(result["seven_divides_cube_automorphism_group_order"])
        self.assertFalse(result["seven_divides_H3_order"])

    def test_result_does_not_claim_alpha_derivation(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_T278_SPECTRAL_AUDIT")
        self.assertEqual(result["interpretation"]["alpha_em"],
                         "OPEN; no derivation claimed")


if __name__ == "__main__":
    unittest.main()
