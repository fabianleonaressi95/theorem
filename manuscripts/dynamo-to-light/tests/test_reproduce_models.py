"""Tests for the reference calculations in ../scripts/reproduce_models.py."""
import importlib.util
import math
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "reproduce_models.py"
SPEC = importlib.util.spec_from_file_location("dynamo_to_light_models", MODULE_PATH)
MODELS = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODELS)


class TestDynamoToLightModels(unittest.TestCase):
    def test_planck_low_frequency_approaches_rayleigh_jeans(self):
        temperature = 3000.0
        nu = 1.0e8
        planck = MODELS.planck_u_nu(nu, temperature)
        classical = MODELS.rayleigh_jeans_u_nu(nu, temperature)
        self.assertAlmostEqual(planck / classical, 1.0, places=5)

    def test_planck_wien_tail_is_finite_and_nonnegative(self):
        value = MODELS.planck_u_nu(1.0e15, 3000.0)
        self.assertGreaterEqual(value, 0.0)
        self.assertTrue(math.isfinite(value))

    def test_photoelectric_threshold_and_stopping_voltage(self):
        threshold = MODELS.photoelectric_threshold_nm(2.2)
        self.assertAlmostEqual(threshold, 563.56, delta=0.1)
        self.assertEqual(MODELS.photoelectric_stopping_voltage(650.0, 2.2), 0.0)
        self.assertGreater(MODELS.photoelectric_stopping_voltage(400.0, 2.2), 0.0)

    def test_film_zero_thickness_is_bare_air_substrate(self):
        self.assertAlmostEqual(MODELS.thin_film_reflectance(550.0, 0.0), 0.0, places=14)

    def test_film_reflectance_is_bounded(self):
        for thickness in (50, 100, 250, 500):
            for wavelength in (400, 550, 700):
                value = MODELS.thin_film_reflectance(wavelength, thickness)
                self.assertGreaterEqual(value, 0.0)
                self.assertLessEqual(value, 1.0)


if __name__ == "__main__":
    unittest.main()
