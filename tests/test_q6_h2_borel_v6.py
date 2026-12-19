"""Exact regression tests for the discrete Q6 Borel V6 model."""
import importlib.util
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits"
          / "audit_q6_h2_borel_v6.py")
SPEC = importlib.util.spec_from_file_location("audit_q6_h2_borel_v6", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


def test_transitive_action_and_stabilizer_order():
    result = AUDIT.compute_certificate()
    assert result["group"]["transitive_on_64_vertices"] is True
    assert result["group"]["orbit_size"] == 64
    assert result["group"]["vertex_stabilizer_order"] == 72
    assert result["group"]["order"] == 4608


def test_exact_stabilizer_invariant_dimension():
    result = AUDIT.compute_certificate()
    inv = result["stabilizer_invariants"]
    assert inv["dimension"] == 1
    assert inv["projector_idempotent_exactly"] is True
    assert inv["projector_rank_exactly"] == 1


def test_rational_borel_higher_cohomology_vanishes():
    result = AUDIT.compute_certificate()
    cohom = result["rational_borel_cohomology"]
    assert cohom["H0_dimension"] == 1
    assert cohom["H_positive_degree"] == "0 in every degree"


def test_scope_is_discrete_vertex_model():
    result = AUDIT.compute_certificate()
    assert "64-point vertex" in result["scope_warning"]
    assert "not the Borel construction of T6" in result["scope_warning"]
