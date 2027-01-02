import unittest
from scripts.audit_geom_naressi_27_parity_z2_cohomology import audit


class TestGeomNaressi27ParityZ2Cohomology(unittest.TestCase):
    def test_full_positive_parity_subcomplex_has_trivial_h1(self):
        result = audit()
        self.assertEqual(result["parity_positive_subcomplex"], {
            "vertices": 24, "edges": 36, "squares": 18,
            "graph_cycle_rank": 15, "rank_boundary_d2": 15,
        })
        self.assertEqual(result["conclusion"],
                         "H1(K_plus;F2)=0 and H1(K_logical;F2)=0")

    def test_each_active_odd_component_is_a_cubical_q3(self):
        result = audit()
        self.assertEqual(
            [c["active_occupation"] for c in result["components"]],
            ["100", "010", "001"],
        )
        for component in result["components"]:
            self.assertEqual(
                (component["vertices"], component["edges"], component["squares"]),
                (8, 12, 6),
            )
            self.assertEqual(component["dim_H1_F2"], 0)

    def test_logical_doublet_subcomplex_has_trivial_h1(self):
        result = audit()
        self.assertEqual(result["logical_SU2_23_doublet"], {
            "vertices": 16, "edges": 24, "squares": 12,
            "graph_cycle_rank": 10, "rank_boundary_d2": 10,
        })

    def test_exact_status_and_scope(self):
        result = audit()
        self.assertEqual(
            result["status"],
            "EXACT_CERTIFICATE_NO_NONTRIVIAL_FLAT_Z2_HOLONOMY",
        )
        self.assertIn("punctured complexes", result["scope_limit"])


if __name__ == "__main__":
    unittest.main()
