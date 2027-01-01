import unittest
from scripts.audits.seven_local_fano_fibres_singer_transport import audit


class TestSevenLocalFanoFibresSingerTransport(unittest.TestCase):
    def test_exact_fibre_transport(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["local_fibres"], 7)
        self.assertTrue(result["singer_transport"]["seventh_power_identity"])
        self.assertEqual(result["singer_transport"]["T386_7_weighted_action"], "EXACT_CERTIFICATE")
        self.assertEqual(result["singer_transport"]["weighted_chain_intertwining_identities"], 2)
        self.assertTrue(result["singer_transport"]["weighted_B7_Q6_fibre_intertwining"])
        self.assertTrue(result["b7_q6_map"]["mod2_image_nonzero"])


if __name__ == "__main__":
    unittest.main()
