import unittest

from audits.bach_escher_godel_measure_bridge import (
    exact_q6_selector_audit,
    fixed_points_of_orbit_action,
    orbit,
    q6_vertices,
)


class TestBachEscherGodelMeasureBridge(unittest.TestCase):
    def test_q6_cardinality_and_regular_action(self):
        vertices = q6_vertices()
        self.assertEqual(len(vertices), 64)
        self.assertEqual(len(set(vertices)), 64)
        group = vertices
        self.assertEqual(len(orbit(vertices[0], group)), 64)

    def test_transitive_q6_orbit_has_no_global_fixed_point(self):
        group = q6_vertices()
        q6_orbit = orbit((0, 0, 0, 0, 0, 0), group)
        self.assertEqual(fixed_points_of_orbit_action(q6_orbit, group), frozenset())

    def test_no_equivariant_section_for_nontrivial_transitive_orbit(self):
        result = exact_q6_selector_audit()
        self.assertFalse(result["equivariant_section_exists"])
        self.assertEqual(result["global_fixed_points"], 0)

    def test_audit_is_exact_and_reproducible(self):
        result = exact_q6_selector_audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["orbit_size"], result["group_order"])


if __name__ == "__main__":
    unittest.main()
