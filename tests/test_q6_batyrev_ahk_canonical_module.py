import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = (Path(__file__).resolve().parents[1] / "scripts"
               / "q6_batyrev_ahk_canonical_module.py")
SPEC = importlib.util.spec_from_file_location(
    "q6_batyrev_ahk_canonical_module", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestCanonicalModuleAHKSearchTarget(unittest.TestCase):
    def test_exact_canonical_dimensions_and_target_profile(self):
        data = MODULE.certificate()
        self.assertEqual(data["canonical_module_dimensions_certified"],
                         {"degree_1": 560, "degree_2": 23921, "degree_3": 83006})
        self.assertEqual(data["ahk_eulerian_target_rank_profile"],
                         [1, 57, 302, 302, 57, 1])

    def test_seven_interior_point_orbits(self):
        data = MODULE.certificate()
        orbits = data["interior_point_S6_orbits"]
        self.assertEqual(len(orbits), 7)
        self.assertEqual(sum(row["orbit_size"] for row in orbits), 560)
        self.assertEqual(
            {tuple(row["sorted_coordinate_multiset"]): row["orbit_size"]
             for row in orbits},
            {
                (1, 1, 2, 3, 4, 4): 180,
                (1, 2, 2, 3, 3, 4): 180,
                (1, 1, 3, 3, 3, 4): 60,
                (1, 2, 2, 2, 4, 4): 60,
                (1, 2, 3, 3, 3, 3): 30,
                (2, 2, 2, 2, 3, 4): 30,
                (2, 2, 2, 3, 3, 3): 20,
            },
        )

    def test_does_not_claim_eta_ranks(self):
        data = MODULE.certificate()
        self.assertFalse(data["eta_multiplication_ranks_computed"])


if __name__ == "__main__":
    unittest.main()
