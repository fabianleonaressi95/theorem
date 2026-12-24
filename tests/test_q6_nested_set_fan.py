import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "q6_nested_set_fan.py"
SPEC = importlib.util.spec_from_file_location("q6_nested_set_fan", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestQ6NestedSetFan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = MODULE.main()

    def test_maximal_flag_has_all_proper_ranks(self):
        flag = self.certificate["maximal_flag_witness"]
        self.assertEqual(flag["proper_flat_ranks_in_maximal_flag"], list(range(1, 129)))
        self.assertEqual(flag["maximal_cone_ray_count"], 128)

    def test_sampled_closures_are_flats_of_expected_rank(self):
        samples = self.certificate["maximal_flag_witness"]["sampled_closures"]
        self.assertEqual(sorted(map(int, samples)), [1, 2, 64, 128, 129])
        for k, item in samples.items():
            self.assertEqual(item["rank"], int(k))
            self.assertEqual(item["is_top"], int(k) == 129)

    def test_factor_and_product_dimensions(self):
        factor = self.certificate["factor_fan"]
        product = self.certificate["product_fan"]
        self.assertEqual(factor["support_dimension"], 128)
        self.assertEqual(factor["ambient_lattice_rank"], 239)
        self.assertEqual(product["support_dimension"], 256)
        self.assertEqual(product["ambient_lattice_rank"], 478)

    def test_chow_degree_and_exchange(self):
        chow = self.certificate["chow"]
        self.assertEqual(chow["factor_top_degree"], 128)
        self.assertEqual(chow["product_top_degree"], 256)
        self.assertIn("swap", chow["involution"])


if __name__ == "__main__":
    unittest.main()
