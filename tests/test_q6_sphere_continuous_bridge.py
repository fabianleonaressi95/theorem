import math
import unittest

import numpy as np

from experiments.q6_sphere_continuous_bridge import (
    PHI,
    Q,
    S,
    golden_section_crossing_parameter,
    sphere_section_radius,
    superaurea_scale,
    vesica_chord,
    vesica_chord_ratio,
    vesica_sphere_section_pair,
)


class TestVesicaSphereContinuousBridge(unittest.TestCase):
    def test_vesica_chord_range_and_inverse(self):
        self.assertAlmostEqual(vesica_chord_ratio(1.0), math.sqrt(3.0), places=13)
        self.assertAlmostEqual(vesica_chord_ratio(2.0), 0.0, places=13)
        self.assertAlmostEqual(vesica_chord_ratio(0.0), 2.0, places=13)
        for target in (0.0, 0.25, 1.0, 1.7, 1.999):
            x = math.sqrt(4.0 - target**2)
            self.assertAlmostEqual(vesica_chord_ratio(x), target, places=12)

    def test_vesica_chord_is_sphere_section_diameter(self):
        for radius, distance in ((1.0, 0.25), (2.5, 1.0), (3.0, 5.5)):
            chord, section_diameter = vesica_sphere_section_pair(radius, distance)
            self.assertAlmostEqual(chord, section_diameter, places=12)
            self.assertAlmostEqual(chord, vesica_chord(radius, distance), places=12)
            self.assertAlmostEqual(
                section_diameter,
                2.0 * sphere_section_radius(radius, distance / 2.0),
                places=12,
            )

    def test_golden_section_and_vesica_representative(self):
        self.assertAlmostEqual(PHI**2, PHI + 1.0, places=13)
        self.assertAlmostEqual(
            sphere_section_radius(1.0, 1.0 / PHI),
            1.0 / math.sqrt(PHI),
            places=13,
        )
        self.assertAlmostEqual(
            vesica_chord(1.0, 2.0 / PHI),
            2.0 / math.sqrt(PHI),
            places=13,
        )

    def test_superaurea_contraction_crosses_golden_level_continuously(self):
        self.assertAlmostEqual(S**3 - S**2 - 1.0, 0.0, places=13)
        self.assertAlmostEqual(Q, S - 1.0, places=13)
        self.assertAlmostEqual(Q, S**-2, places=13)
        t_star = golden_section_crossing_parameter()
        self.assertGreater(t_star, 0.0)
        self.assertLess(t_star, 1.0)
        self.assertAlmostEqual(
            superaurea_scale(t_star),
            1.0 / math.sqrt(PHI),
            places=12,
        )

    def test_invalid_vesica_domain_rejected(self):
        with self.assertRaises(ValueError):
            vesica_chord_ratio(2.01)
        with self.assertRaises(ValueError):
            vesica_sphere_section_pair(1.0, 2.01)


if __name__ == "__main__":
    unittest.main()
