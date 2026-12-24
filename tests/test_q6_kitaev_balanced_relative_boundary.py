"""Regression tests for the balanced Q6 relative-boundary CSS audit."""
import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_q6_kitaev_balanced_relative_boundary.py"
SPEC = importlib.util.spec_from_file_location("q6_balanced_audit", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


def test_boundary_components_and_relative_cells():
    counts, ranks = AUDIT.relative_chain_audit()
    assert len(AUDIT.A0) == 4
    assert len(AUDIT.A1) == 4
    assert counts[0] == 56
    assert counts[1] == 184


def test_relative_css_parameters():
    result = AUDIT.audit()["css"]
    assert result["n"] == 184
    assert result["rank_HX"] == 56
    assert result["rank_HZ"] == 127
    assert result["k"] == 1
    assert result["dX"] == 4
    assert result["dZ"] == 16
    assert result["distance"] == 4


def test_relative_boundary_chain_identity():
    cells = {k: AUDIT.cells_of_dimension(k) for k in range(7)}
    for k in (2, 3):
        lower = {c: i for i, c in enumerate(cells[k - 1])}
        middle = {c: i for i, c in enumerate(cells[k])}
        upper = {c: i for i, c in enumerate(cells[k + 1])}
        d_k = AUDIT.boundary_columns(k, lower)
        d_k1 = AUDIT.boundary_columns(k + 1, middle)
        # Each column of d_k composed with d_{k+1} must vanish over F2.
        for col in d_k1:
            image = 0
            j = 0
            while col:
                if col & 1:
                    image ^= d_k[j]
                col >>= 1
                j += 1
            assert image == 0
