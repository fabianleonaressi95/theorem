import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "geom_bb_21_audit",
    ROOT / "scripts" / "audit_geom_bb_21_pascal_fano_obstruction.py",
)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestGeomBB21PascalFanoObstruction(unittest.TestCase):
    def test_fano_plane_has_seven_points_and_lines(self):
        self.assertEqual(len(AUDIT.fano_points()), 7)
        self.assertEqual(len(AUDIT.fano_lines()), 7)

    def test_each_pair_lies_on_exactly_one_line(self):
        from itertools import combinations

        counts = {}
        for line in AUDIT.fano_lines():
            for pair in combinations(line, 2):
                counts[pair] = counts.get(pair, 0) + 1
        self.assertEqual(len(counts), 21)
        self.assertEqual(set(counts.values()), {1})

    def test_no_six_point_subset_is_a_cap(self):
        from itertools import combinations

        lines = [set(line) for line in AUDIT.fano_lines()]
        for subset in combinations(AUDIT.fano_points(), 6):
            subset = set(subset)
            self.assertTrue(any(line <= subset for line in lines))

    def test_pair_count_obstruction(self):
        self.assertEqual(6 * 5 // 2, 15)
        self.assertGreater(15, len(AUDIT.fano_lines()))


if __name__ == "__main__":
    unittest.main()
