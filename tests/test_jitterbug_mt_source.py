from fractions import Fraction
import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_jitterbug_mt_source.py"
SPEC = importlib.util.spec_from_file_location("audit_jitterbug_mt_source", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestJitterbugTetrahedralSourceAudit(unittest.TestCase):
    def test_exact_dihedral_cosines(self):
        report = AUDIT.audit()
        self.assertEqual(report["tan_half_phi_squared"], 2)
        self.assertEqual(report["cos_phi_exact"], Fraction(-1, 3))
        self.assertEqual(report["cos_tetrahedral_dihedral_exact"], Fraction(1, 3))

    def test_opposite_plane_pairing_and_normal_orientation(self):
        report = AUDIT.audit()
        self.assertTrue(report["all_eight_planes_paired_once"])
        self.assertEqual(report["opposite_plane_pairs"],
                         ((1, 8), (2, 7), (3, 6), (4, 5)))
        self.assertEqual(report["oriented_normal_pattern"],
                         ("out", "in", "out", "in", "out", "in", "out", "in"))

    def test_second_solution_relations_and_truncated_tetrahedron_ratio(self):
        report = AUDIT.audit()
        self.assertTrue(report["second_solution_relations_exact"])
        self.assertEqual(report["reported_intermediate_edge_ratio"], (1, 2))
        self.assertEqual(report["reported_endpoint_edge_ratios"], ((0, 1), (1, 1)))

    def test_does_not_claim_unperformed_jacobian(self):
        report = AUDIT.audit()
        self.assertEqual(report["panel_coordinate_curve"], "NOT_RECONSTRUCTED")
        self.assertEqual(report["screw_jacobian_rank"], "OPEN")


if __name__ == "__main__":
    unittest.main()
