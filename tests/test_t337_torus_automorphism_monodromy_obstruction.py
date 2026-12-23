import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t337_torus_automorphism_monodromy_obstruction.py"
SPEC = importlib.util.spec_from_file_location("t337_automorphism_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T337TorusAutomorphismObstructionTests(unittest.TestCase):
    def test_exact_simplicial_automorphism_group_and_h1_image(self):
        data = MODULE.audit()
        self.assertEqual(data["simplicial_automorphism_group_order"], 24)
        self.assertEqual(data["H1_rank"], 2)
        self.assertEqual(
            data["induced_H1_image"],
            [[[-1, 0], [0, -1]], [[1, 0], [0, 1]]],
        )
        self.assertEqual(data["H1_action_multiplicities"], {
            "identity": 12,
            "minus_identity": 12,
        })

    def test_fixed_lsop_has_trivial_simplicial_stabilizer(self):
        data = MODULE.audit()
        self.assertEqual(data["chosen_T326_LSOP_stabilizer_order"], 1)
        self.assertEqual(
            data["chosen_T326_LSOP_stabilizer"],
            [list(range(12))],
        )

    def test_hesse_generators_are_not_induced_by_fixed_automorphisms(self):
        data = MODULE.audit()
        self.assertEqual(
            data["T334_Hesse_nontrivial_unipotent_checks"],
            [True, True, True, True],
        )
        self.assertFalse(data["Hesse_matrices_induced_by_fixed_simplicial_automorphisms"])
        self.assertFalse(data["Hesse_matrices_induced_on_fixed_T326_Artinian_quotient"])
        self.assertIn("subdivision", data["scope"])


if __name__ == "__main__":
    unittest.main()
