import unittest

from scripts.audits.q6_bgn_s3_curved_edge_connection import audit


class TestBGNS3DescentObstruction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_quotient_dimension_and_s3_relations(self):
        self.assertEqual(self.result["quotient_dimension"], 21)
        self.assertEqual(len(self.result["generator_results"]), 2)

    def test_does_not_claim_unverified_descent(self):
        for item in self.result["generator_results"]:
            self.assertGreaterEqual(item["rank_stack_O_OT"], item["rank_O"])
            self.assertEqual(
                item["kernel_invariant"],
                item["rank_stack_O_OT"] == item["rank_O"],
            )

    def test_classifies_candidate_from_exact_rank(self):
        expected = (
            "EXACT_DESCENT_OBSTRUCTION"
            if any(not x["kernel_invariant"] for x in self.result["generator_results"])
            else "DESCENT_NOT_REFUTED"
        )
        self.assertEqual(self.result["status"], expected)


if __name__ == "__main__":
    unittest.main()
