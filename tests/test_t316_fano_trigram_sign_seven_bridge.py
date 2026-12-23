import unittest
from scripts.audits.t316_fano_trigram_sign_seven_bridge import (
    POWER_VECTORS, verify_fano_trigram_bridge, existing_q6_sign_audit, build_result,
)


class TestT316FanoTrigramSignSevenBridge(unittest.TestCase):
    def test_seven_nonzero_trigrams(self):
        self.assertEqual(set(POWER_VECTORS), set(range(1, 8)))

    def test_fano_incidence(self):
        self.assertEqual(len(verify_fano_trigram_bridge()), 7)

    def test_q6_sign_multiplicity(self):
        result = existing_q6_sign_audit()
        self.assertEqual(result["sign_isotypic_multiplicity_over_Q"], 7)
        self.assertEqual(result["dim_H2_Q6_two_skeleton"], 111)

    def test_no_canonical_identification_claim(self):
        self.assertEqual(
            build_result()["comparison_status"],
            "EXACT_CARDINALITY_AND_INCIDENCE; NO_CANONICAL_IDENTIFICATION",
        )


if __name__ == "__main__":
    unittest.main()
