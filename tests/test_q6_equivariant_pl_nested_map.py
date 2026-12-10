import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "q6_equivariant_pl_nested_map.py"
SPEC = importlib.util.spec_from_file_location("q6_equivariant_pl_nested_map", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestQ6EquivariantPLNestedMap(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = MODULE.main()

    def test_exact_closure_rank_profile(self):
        checks = self.certificate["exact_checks"]
        self.assertEqual(checks["cell_closures"], 496)
        self.assertEqual(checks["vertex_closure_ranks"], [15])
        self.assertEqual(checks["edge_closure_ranks"], [5])
        self.assertEqual(checks["square_closure_ranks"], [1])
        self.assertTrue(checks["closure_may_strictly_enlarge_incidence_sets"])
        flats = self.certificate["cell_flat_closures"]
        self.assertEqual(len(flats), 496)
        self.assertTrue(all(isinstance(value, list) for value in flats.values()))

    def test_all_cell_flags_are_nested(self):
        checks = self.certificate["exact_checks"]
        self.assertTrue(checks["all_cell_chains_map_to_nested_chains"])
        self.assertEqual(checks["full_vertex_edge_square_flags"], 1920)

    def test_map_is_equivariant_without_claiming_embedding(self):
        mapping = self.certificate["map"]
        self.assertTrue(mapping["equivariant"])
        self.assertEqual(mapping["injective"], "not claimed")
        self.assertEqual(mapping["homeomorphism"], "not claimed")

    def test_equivariant_homeomorphism_obstruction(self):
        obstruction = self.certificate["dimension_obstruction"]
        self.assertFalse(obstruction["equivariant_PL_homeomorphism"])
        self.assertEqual(obstruction["PL_double_dimension"], 2)
        self.assertEqual(obstruction["product_fan_support_dimension"], 256)
        self.assertEqual(obstruction["PL_fixed_set_dimension"], 0)
        self.assertEqual(obstruction["fan_fixed_set_dimension"], 128)


if __name__ == "__main__":
    unittest.main()
