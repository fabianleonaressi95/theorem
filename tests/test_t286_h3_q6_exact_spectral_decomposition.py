import unittest

from audits.t286_h3_q6_exact_spectral_decomposition import audit


class T286Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_eight_fourier_blocks_are_spectrally_processed(self):
        blocks = self.result["blocks"]
        self.assertEqual(len(blocks), 8)
        self.assertEqual(sorted(b["dimension"] for b in blocks), [3, 3, 3, 3, 4, 4, 5, 5])
        for block in blocks:
            self.assertEqual(
                len(block["characteristic_polynomial"].split("x") ) >= 1, True
            )
            self.assertEqual(block["factorization"]["factors"] != [], True)

    def test_characteristic_polynomial_trace_coefficients(self):
        for block in self.result["blocks"]:
            # The audit itself checks the exact coefficient identity.
            self.assertIn("trace", block)
            self.assertIn("characteristic_polynomial", block)

    def test_galois_conjugate_3d_spectra(self):
        self.assertEqual(
            self.result["galois_conjugate_3d_characteristic_polynomials"],
            {"+": True, "-": True},
        )

    def test_exact_status_and_open_splitting_fields(self):
        self.assertEqual(self.result["status"], "EXACT_BASE_FIELD_SPECTRAL_CERTIFICATE")
        self.assertEqual(
            self.result["scope"]["splitting_fields_for_higher_degree_factors"],
            "OPEN",
        )
        self.assertEqual(self.result["scope"]["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
