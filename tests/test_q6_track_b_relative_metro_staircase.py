import unittest

from scripts.audits.q6_track_b_relative_metro_staircase import (
    build_relative_metro, local_volume_numerators, monotone_paths,
)


class RelativeMetroStaircaseTests(unittest.TestCase):
    def test_local_staircase_template_is_exact(self):
        paths = monotone_paths(2, 4)
        self.assertEqual(len(paths), 15)
        self.assertTrue(all(len(path) == 7 for path in paths))
        self.assertEqual(sum(local_volume_numerators()), 22)
        self.assertEqual(sorted(local_volume_numerators()),
                         [1] * 10 + [2] * 4 + [4])

    def test_constructs_common_relative_metro_and_all_star_filtrations(self):
        result = build_relative_metro()
        report = result["report"]
        self.assertEqual(report["ambient"]["six_simplices"], 46080)
        self.assertEqual(report["Gamma"]["f_vector"], [304, 1152, 960])
        self.assertTrue(report["Gamma"]["induced"])
        self.assertEqual(report["U"]["six_simplices"], 691200)
        self.assertEqual(report["U"]["boundary_five_simplices"], 460800)
        self.assertTrue(report["filtration"]["star_union_identity_all_prefixes"])
        self.assertEqual(result["six_facets"].shape, (691200, 7))
        self.assertEqual(result["boundary_facets"].shape, (460800, 6))
        self.assertEqual(len(result["six_birth_rank"]), 691200)

    def test_prefix_manifold_gate_is_not_overclaimed(self):
        report = build_relative_metro()["report"]
        self.assertEqual(
            report["filtration"]["prefix_neighbourhood_manifold_and_SDR_gates"],
            "OPEN",
        )


if __name__ == "__main__":
    unittest.main()
