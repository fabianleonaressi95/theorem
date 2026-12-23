import unittest
from scripts.audits.t316_gl32_full_h2_character_extension import (
    all_gl32, conjugacy_classes, inverse_table, build_audit,
)


class TestT316GL32FullH2CharacterExtension(unittest.TestCase):
    def test_group_and_conjugacy_classes(self):
        group = all_gl32()
        self.assertEqual(len(group), 168)
        classes = conjugacy_classes(group, inverse_table(group))
        self.assertEqual([len(c) for _, c in classes], [1, 21, 56, 42, 24, 24])
        self.assertEqual([o for o, _ in classes], [1, 2, 3, 4, 7, 7])

    def test_exact_character_restriction(self):
        result = build_audit()
        self.assertEqual(result["candidate_restriction_to_S4"],
                         result["Q6_H2_character_on_S4_classes"])

    def test_seven_7d_summands_each_supply_one_sign_line(self):
        result = build_audit()
        self.assertEqual(result["GL3_irrep_multiplicities"]["7D irreducible"], 7)
        self.assertEqual(result["7D_irrep_sign_multiplicity_on_S4"], 1)


if __name__ == "__main__":
    unittest.main()
