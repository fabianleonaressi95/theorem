import unittest

from scripts.audit_vesica_jitterbug_mt_endpoint_identifications import audit


class MTEndpointIdentificationTests(unittest.TestCase):
    def test_identification_models_are_separately_assembled(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        variants = report["variants"]
        self.assertEqual(variants["labelled_reference"]["body_count"], 20)
        self.assertEqual(variants["labelled_reference"]["internal_nullity"], 3)
        self.assertEqual(variants["panel_pairs_welded"]["panel_body_count"], 4)
        self.assertEqual(variants["panel_pairs_welded"]["DAP_body_count"], 12)
        self.assertEqual(variants["panel_pairs_welded"]["jacobian_shape"], [120, 96])
        self.assertEqual(variants["panel_pairs_welded"]["quotient_dimension"], 90)
        self.assertEqual(variants["panel_pairs_welded"]["quotient_rank"], 90)
        self.assertEqual(variants["panel_pairs_welded"]["internal_nullity"], 0)
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["panel_body_count"], 4)
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["DAP_body_count"], 6)
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["jacobian_shape"], [120, 60])
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["quotient_dimension"], 54)
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["quotient_rank"], 54)
        self.assertEqual(variants["panel_pairs_and_DAP_pairs_welded"]["internal_nullity"], 0)
        for item in variants.values():
            self.assertEqual(item["quotient_rank"] + item["internal_nullity"], item["quotient_dimension"])
            self.assertEqual(item["full_rank"] + item["full_nullity"], 6 * item["body_count"])


if __name__ == "__main__":
    unittest.main()
