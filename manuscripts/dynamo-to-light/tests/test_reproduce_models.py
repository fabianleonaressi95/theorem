import math
import unittest

from scripts.reproduce_models import (
    photoelectric_stopping_voltage,
    photoelectric_threshold_nm,
    planck_u_nu,
    rayleigh_jeans_u_nu,
    thin_film_reflectance,
)


class TestDynamoToLightModels(unittest.TestCase):
    def test_planck_low_frequency_approaches_rayleigh_jeans(self):
        temperature = 3000.0
        nu = 1.0e8
        planck = planck_u_nu(nu, temperature)
        classical = rayleigh_jeans_u_nu(nu, temperature)
        self.assertAlmostEqual(planck / classical, 1.0, places=5)

    def test_planck_wien_tail_is_finite_and_nonnegative(self):
        self.assertGreaterEqual(planck_u_nu(1.0e15, 3000.0), 0.0)
        self.assertTrue(math.isfinite(planck_u_nu(1.0e15, 3000.0)))

    def test_photoelectric_threshold_and_stopping_voltage(self):
        threshold = photoelectric_threshold_nm(2.2)
        self.assertAlmostEqual(threshold, 563.56, delta=0.1)
        self.assertEqual(photoelectric_stopping_voltage(650.0, 2.2), 0.0)
        self.assertGreater(photoelectric_stopping_voltage(400.0, 2.2), 0.0)

    def test_film_zero_thickness_is_bare_air_substrate(self):
        # With air on both sides and zero film thickness, reflectance vanishes.
        self.assertAlmostEqual(thin_film_reflectance(550.0, 0.0), 0.0, places=14)

    def test_film_reflectance_is_bounded(self):
        for thickness in (50, 100, 250, 500):
            for wavelength in (400, 550, 700):
                value = thin_film_reflectance(wavelength, thickness)
                self.assertGreaterEqual(value, 0.0)
                self.assertLessEqual(value, 1.0)


if __name__ == "__main__":
    unittest.main()
