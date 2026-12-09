import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "audit_64tg_rigid_cell_face_adjacency",
    ROOT / "scripts" / "audit_64tg_rigid_cell_face_adjacency.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class Test64TGRigidCellFaceAdjacency(unittest.TestCase):
    def test_interior_cell_face_graph_is_connected_and_manifold(self):
        report = MODULE.audit()
        self.assertEqual(report["interior_cells"], 94)
        self.assertEqual(report["cell_counts"], {
            "tetrahedron": 56,
            "octahedron": 14,
            "square_pyramid": 24,
        })
        self.assertEqual(report["shared_triangular_faces"], 200)
        self.assertEqual(report["boundary_triangles"], 32)
        self.assertEqual(report["boundary_squares"], 24)
        self.assertEqual(report["nonmanifold_faces"], 0)
        self.assertEqual(report["face_adjacency_components"], [94])
        self.assertTrue(report["all_checks_passed"])

    def test_rigid_cell_no_internal_flex_statement_is_conditional(self):
        report = MODULE.audit()
        statement = report["rigidity_statement"]
        self.assertIn("If each", statement)
        self.assertIn("rigid body", statement)
        self.assertIn("no internal flex", statement)
        self.assertIn("not_claimed", report["scope"])
        self.assertIn(
            "rigidity if cell shapes are allowed to deform",
            report["scope"]["not_claimed"],
        )


if __name__ == "__main__":
    unittest.main()
