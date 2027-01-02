import unittest

from scripts.audits.integral_b7_q6_chain_map import audit


class IntegralB7Q6ChainMapTests(unittest.TestCase):
    def test_integral_equivariant_chain_map_and_mod2_reduction(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(
            result["integral_chain_map"]["fundamental_class_image"],
            "z = boundary(cube_012)-boundary(cube_345)"
        )
        self.assertTrue(result["mod2_reduction"]["well_defined"])
        self.assertTrue(result["mod2_reduction"]["fundamental_class_image_nonzero"])
        self.assertEqual(result["mod2_reduction"]["status"], "EXACT_CERTIFICATE")


if __name__ == "__main__":
    unittest.main()
