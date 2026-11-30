import unittest

from audits.q6_continuum_borel_selector import audit_level


class Q6ContinuumBorelSelectorTests(unittest.TestCase):
    def test_refinement_levels_preserve_klein_four_action(self):
        for n in (1, 2, 4, 8):
            with self.subTest(n=n):
                report = audit_level(n)
                self.assertTrue(report["vertex_action_preserves_carrier"])
                self.assertTrue(report["edge_action_preserves_carrier"])
                self.assertTrue(report["face_action_preserves_carrier"])

    def test_refined_vertex_orbits_are_free_and_selector_is_exact(self):
        expected = {1: 16, 2: 124, 4: 700, 8: 3292}
        for n, orbit_count in expected.items():
            with self.subTest(n=n):
                report = audit_level(n)
                self.assertTrue(report["all_vertex_orbits_have_size_four"])
                self.assertTrue(report["orbit_partition_exact"])
                self.assertEqual(report["vertex_orbit_count"], orbit_count)
                self.assertTrue(report["lex_selector_orbit_membership"])
                self.assertTrue(report["lex_selector_idempotence"])


if __name__ == "__main__":
    unittest.main()
