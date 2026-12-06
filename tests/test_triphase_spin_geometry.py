import unittest
from fractions import Fraction as F

from scripts.audit_triphase_spin_geometry import (
    HALF, SQRT3_HALF, ZERO, ONE, qmul, qpow, mm, tr, lorentz_boost_x,
    local_dirac_covariance_check,
)


class TestTriphaseSpinGeometry(unittest.TestCase):
    def test_spin_lift_has_order_six(self):
        q = (HALF, SQRT3_HALF, ZERO, ZERO)
        minus_one = ((F(-1), F(0)), ZERO, ZERO, ZERO)
        one = (ONE, ZERO, ZERO, ZERO)
        self.assertEqual(qpow(q, 3), minus_one)
        self.assertEqual(qpow(q, 6), one)

    def test_quaternion_norm_is_one(self):
        q = (HALF, SQRT3_HALF, ZERO, ZERO)
        qbar = (HALF, (F(0), F(-1, 2)), ZERO, ZERO)
        self.assertEqual(qmul(q, qbar), (ONE, ZERO, ZERO, ZERO))

    def test_vesica_chord_squared(self):
        self.assertEqual(F(9, 4) + F(3, 4), F(3))

    def test_lorentz_boost_preserves_minkowski_metric(self):
        lam = lorentz_boost_x()
        eta = (
            (F(-1), F(0), F(0), F(0)),
            (F(0), F(1), F(0), F(0)),
            (F(0), F(0), F(1), F(0)),
            (F(0), F(0), F(0), F(1)),
        )
        self.assertEqual(mm(mm(tr(lam), eta), lam), eta)

    def test_local_dirac_covariance_identity(self):
        self.assertTrue(local_dirac_covariance_check())


if __name__ == "__main__":
    unittest.main()
