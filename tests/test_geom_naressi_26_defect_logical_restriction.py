import unittest
from scripts.audit_geom_naressi_26_defect_logical_restriction import (
    parity_pf, translated_cycle, wilson,
)


class TestGeomNaressi26(unittest.TestCase):
    def test_logical_doublet_has_trivial_restricted_holonomy(self):
        basis = ((0, 1, 0), (0, 0, 1))
        self.assertEqual(tuple(wilson(translated_cycle(q)) for q in basis),
                         (1, 1))
        for q in basis:
            self.assertTrue(all(parity_pf(v) == 1
                                for v in translated_cycle(q)))

    def test_all_pf_plus_spectator_cycles_are_trivial(self):
        from itertools import product
        for q in product((0, 1), repeat=3):
            if sum(q) % 2:
                self.assertEqual(wilson(translated_cycle(q)), 1)

    def test_nontrivial_sign_is_in_opposite_parity_sector(self):
        basis = ((0, 0, 0), (0, 1, 1))
        self.assertEqual(tuple(wilson(translated_cycle(q)) for q in basis),
                         (-1, 1))
        self.assertTrue(all(parity_pf(v) == -1
                            for v in translated_cycle(basis[0])))


if __name__ == "__main__":
    unittest.main()
