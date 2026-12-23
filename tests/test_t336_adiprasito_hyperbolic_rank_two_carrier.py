import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t336_adiprasito_hyperbolic_rank_two_carrier.py"
SPEC = importlib.util.spec_from_file_location("t336_carrier", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T336HyperbolicRankTwoCarrierTests(unittest.TestCase):
    def test_t326_marked_pair_is_integral_and_unimodular(self):
        data = MODULE.audit()
        self.assertEqual(data["T326_pairing_u_beta"], 1)
        self.assertEqual(len(data["T326_beta"]), 15)
        self.assertTrue(all(isinstance(x, int) for x in data["T326_beta"]))
        self.assertTrue(data["alternating_form_unimodular"])
        self.assertEqual(data["alternating_form_matrix"], [[0, 1], [-1, 0]])

    def test_all_hesse_generators_preserve_the_alternating_form(self):
        data = MODULE.audit()
        self.assertEqual(data["local_symplectic_checks"], [True] * 4)
        self.assertEqual(data["ordered_product"], [[1, 0], [0, 1]])

    def test_intertwiner_and_epistemic_boundary_are_explicit(self):
        data = MODULE.audit()
        self.assertEqual(data["integral_symplectic_intertwiner"], [[1, 0], [0, 1]])
        self.assertEqual(data["natural_action_on_full_Adiprasito_algebra"], "OPEN")
        self.assertEqual(data["combinatorial_induction_of_monodromy"], "OPEN")
        self.assertEqual(data["path_level_identification_of_T334_product"], "OPEN")


if __name__ == "__main__":
    unittest.main()
