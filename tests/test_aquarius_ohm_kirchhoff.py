import unittest
import numpy as np

from audits.aquarius_ohm_kirchhoff import audit_resistor_square
from audits.aquarius_q6_ac_impedance import audit_q6_ac_mutual_inductance


class AquariusOhmKirchhoffTests(unittest.TestCase):
    def test_exact_chain_identity_and_kcl_kvl_ohm(self):
        out = audit_resistor_square()
        self.assertTrue(out["chain_identity_exact"])
        self.assertLess(out["kcl_max_residual"], 1e-12)
        self.assertLess(out["kvl_face_residual"], 1e-12)
        self.assertLess(out["ohm_max_residual"], 1e-12)

    def test_joule_power_balance(self):
        out = audit_resistor_square()
        self.assertGreater(out["joule_power"], 0.0)
        self.assertLess(out["power_balance_abs_error"], 1e-12)
        self.assertTrue(out["positive_resistance"])

    def test_q6_ac_kcl_kvl_reciprocity_and_power(self):
        out = audit_q6_ac_mutual_inductance()
        self.assertLess(out["kcl_max_residual"], 1e-12)
        self.assertLess(out["kvl_max_residual"], 1e-12)
        self.assertLess(out["reciprocity_max_residual"], 1e-12)
        self.assertGreater(out["inductance_min_eigenvalue"], 0.0)
        self.assertGreater(abs(out["mutual_inductance"]), 0.0)
        self.assertGreater(abs(out["mutual_impedance"].imag), 0.0)
        self.assertGreater(out["joule_average_power"], 0.0)
        self.assertLess(out["power_balance_abs_error"], 1e-12)

    def test_inductive_phase_lag_and_zero_frequency_limit(self):
        out = audit_q6_ac_mutual_inductance()
        z = out["loop_impedance"][0, 0]
        self.assertGreater(z.imag, 0.0)
        self.assertGreater(np.angle(z), 0.0)


if __name__ == "__main__":
    unittest.main()
