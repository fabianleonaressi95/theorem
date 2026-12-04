import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "audit_64tg_rigid_cell_face_adjacency",
    ROOT / "scripts" / "audit_64tg_rigid_cell_face_adjacency.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_64tg_interior_cell_face_graph_is_connected_and_manifold():
    report = MODULE.audit()
    assert report["interior_cells"] == 94
    assert report["cell_counts"] == {
        "tetrahedron": 56,
        "octahedron": 14,
        "square_pyramid": 24,
    }
    assert report["shared_triangular_faces"] == 200
    assert report["boundary_triangles"] == 32
    assert report["boundary_squares"] == 24
    assert report["nonmanifold_faces"] == 0
    assert report["face_adjacency_components"] == [94]
    assert report["all_checks_passed"]


def test_rigid_cell_no_internal_flex_statement_is_conditional():
    report = MODULE.audit()
    statement = report["rigidity_statement"]
    assert "If each" in statement
    assert "rigid body" in statement
    assert "no internal flex" in statement
    assert "not claimed" in report["scope"]
    assert "rigidity if cell shapes are allowed to deform" in report["scope"]["not_claimed"]
