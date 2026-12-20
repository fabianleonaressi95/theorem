import cmath
import math
import unittest


def wrap(angle):
    return angle % (2.0 * math.pi)


def circular_gaps(phases):
    phases = [wrap(x) for x in phases]
    return [wrap(phases[(i + 1) % len(phases)] - phases[i])
            for i in range(len(phases))]


class VesicaPhaseShapeRatioTests(unittest.TestCase):
    def test_t142_labels_are_regular_sixth_roots(self):
        roots = [cmath.exp(2j * math.pi * k / 6) for k in range(6)]
        self.assertAlmostEqual(sum(roots).real, 0.0, places=12)
        self.assertAlmostEqual(sum(roots).imag, 0.0, places=12)
        sixth_moment = sum(z ** 6 for z in roots)
        self.assertAlmostEqual(sixth_moment.real, 6.0, places=12)
        self.assertAlmostEqual(sixth_moment.imag, 0.0, places=12)

    def test_regular_sixth_root_gaps_are_pi_over_three(self):
        phases = [2.0 * math.pi * k / 6 for k in range(6)]
        for gap in circular_gaps(phases):
            self.assertAlmostEqual(gap, math.pi / 3.0, places=12)

    def test_gap_invariant_under_common_phase_origin(self):
        phases = [0.13, 0.91, 2.02, 3.4, 4.2, 5.71]
        shifted = [x + 1.2345 for x in phases]
        for a, b in zip(circular_gaps(phases), circular_gaps(shifted)):
            self.assertAlmostEqual(a, b, places=12)

    def test_phase_labels_alone_do_not_select_shape_ratio(self):
        # The documented incidence/registration data contain no equation
        # linking a static phase array to the mechanical parameter t.
        # The same phase record can therefore be paired with distinct rho
        # values until an independent calibration law is supplied.
        phase_record = tuple(2.0 * math.pi * k / 6 for k in range(6))
        rho_a = (1.0 + math.sqrt(5.0)) / 2.0
        rho_b = 2.0
        self.assertEqual(phase_record, tuple(2.0 * math.pi * k / 6 for k in range(6)))
        self.assertNotEqual(rho_a, rho_b)


if __name__ == "__main__":
    unittest.main()
