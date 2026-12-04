import unittest

import numpy as np

from audits.aquarius_rotating_field_flux import (
    evaluate_loop_fluxes,
    induced_emf_phasor,
    polygon_area_vector,
    polygon_flux_phasor,
    rotating_three_phase_field_phasor,
)


class AquariusRotatingFieldFluxTests(unittest.TestCase):
    def setUp(self):
        # A 2 m^2 square in the yz-plane, with +x oriented area vector.
        self.loop = np.array([
            [0.0, -1.0, -1.0],
            [0.0,  1.0, -1.0],
            [0.0,  1.0,  1.0],
            [0.0, -1.0,  1.0],
        ])

    def test_oriented_area_vector_and_translation_invariance(self):
        expected = np.array([4.0, 0.0, 0.0])
        np.testing.assert_allclose(polygon_area_vector(self.loop), expected)
        np.testing.assert_allclose(
            polygon_area_vector(self.loop + np.array([8.0, -3.0, 2.0])),
            expected,
        )
        np.testing.assert_allclose(
            polygon_area_vector(self.loop[::-1]), -expected)

    def test_balanced_three_phase_resultant_and_flux(self):
        bp = 0.2
        b_hat = rotating_three_phase_field_phasor(bp)
        np.testing.assert_allclose(b_hat, 1.5 * bp * np.array([1.0, -1.0j, 0.0]))
        linkage, area_vec = polygon_flux_phasor(self.loop, bp, turns=50)
        self.assertAlmostEqual(linkage.real, 50 * 4.0 * 1.5 * bp)
        self.assertAlmostEqual(linkage.imag, 0.0)
        np.testing.assert_allclose(area_vec, [4.0, 0.0, 0.0])

    def test_phase_shift_orientation_reversal_and_faraday_scaling(self):
        bp, omega, phase = 0.12, 17.0, np.pi / 3
        linkage, _ = polygon_flux_phasor(
            self.loop, bp, turns=7, phase=phase)
        expected = 7 * 4.0 * 1.5 * bp * np.exp(1j * phase)
        self.assertAlmostEqual(abs(linkage - expected), 0.0, places=12)
        reversed_linkage, _ = polygon_flux_phasor(
            self.loop[::-1], bp, turns=7, phase=phase)
        self.assertAlmostEqual(abs(reversed_linkage + linkage), 0.0, places=12)
        emf = induced_emf_phasor(linkage, omega)
        self.assertAlmostEqual(abs(emf), omega * abs(linkage), places=12)
        self.assertAlmostEqual(abs(induced_emf_phasor(linkage, 2*omega)),
                               2 * abs(emf), places=12)

    def test_multiple_loops_and_out_of_plane_component(self):
        # A loop normal to z sees no flux from a field rotating strictly in xy.
        loop_z = np.array([
            [-1.0, -1.0, 0.0], [1.0, -1.0, 0.0],
            [1.0, 1.0, 0.0], [-1.0, 1.0, 0.0],
        ])
        fluxes, areas = evaluate_loop_fluxes(
            [self.loop, loop_z], 0.1, turns=[10, 20])
        self.assertGreater(abs(fluxes[0]), 0.0)
        self.assertEqual(fluxes[1], 0.0j)
        self.assertEqual(areas.shape, (2, 3))

    def test_rejects_nonplanar_and_degenerate_polygons(self):
        nonplanar = self.loop.copy()
        nonplanar[2, 0] += 0.1
        with self.assertRaises(ValueError):
            polygon_area_vector(nonplanar)
        with self.assertRaises(ValueError):
            polygon_area_vector(np.zeros((4, 3)))


if __name__ == "__main__":
    unittest.main()
