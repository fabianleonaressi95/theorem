import unittest
from scripts.audits.seven_local_fano_fibres_singer_transport import audit


class TestSevenLocalFanoFibresSingerTransport(unittest.TestCase):
    def test_exact_fibre_transport(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["local_fibres"], 7)
        self.assertTrue(result["singer_transport"]["seventh_power_identity"])
        self.assertTrue(result["b7_q6_map"]["mod2_image_nonzero"])


if __name__ == "__main__":
    unittest.main()
