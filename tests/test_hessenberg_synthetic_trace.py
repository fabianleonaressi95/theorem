import unittest

from scripts.audits.audit_hessenberg_synthetic_trace import (
    LEMMA1_CONSTRUCTION,
    LEMMA1_PAPPUS,
    LEMMA3_CONSTRUCTION,
    LEMMA3_PAPPUS,
    ROTATIONS,
    audit,
    swap_alternative,
)


class HessenbergSyntheticTraceTests(unittest.TestCase):
    def test_trace_audit(self):
        audit()

    def test_three_cyclic_alternatives(self):
        self.assertEqual(len(ROTATIONS), 3)
        self.assertEqual([x.vertex for x in ROTATIONS], ["A1", "A2", "A3"])

    def test_triangle_swap_is_involution(self):
        for item in ROTATIONS:
            self.assertEqual(swap_alternative(swap_alternative(item)), item)

    def test_pappus_step_counts(self):
        self.assertEqual(len(LEMMA1_CONSTRUCTION), 6)
        self.assertEqual(len(LEMMA1_PAPPUS), 3)
        self.assertEqual(len(LEMMA3_CONSTRUCTION), 2)
        self.assertEqual(len(LEMMA3_PAPPUS), 3)


if __name__ == "__main__":
    unittest.main()
