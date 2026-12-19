import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "psu_antitwin_bimetric_throat_bianchi.py"
spec = importlib.util.spec_from_file_location("throat_bianchi", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_direct_and_factored_bianchi_divergence_agree():
    out = module.radial_bianchi_residual(
        1.4, 0.9, 1.2, 1.1, 2.3, 0.17, -0.11, 0.06, 0.24,
        (0.13, -0.7, 0.21, 0.08))
    assert abs(out["factorization_residual"]) < 1e-12


def test_radial_bianchi_identity_at_reflection_symmetric_throat():
    out = module.radial_bianchi_residual(
        1.4, 0.9, 1.2, 1.1, 0.5, 0.0, 0.0, 0.0, 0.0,
        (0.13, -0.7, 0.21, 0.08))
    assert abs(out["direct"]) < 1e-12


def test_throat_constraint_when_evenness_is_not_assumed():
    out = module.radial_bianchi_residual(
        1.4, 0.9, 1.2, 1.1, 0.5, 0.17, -0.11, 0.06, 0.0,
        (0.13, -0.7, 0.21, 0.08))
    p, q = module.bianchi_terms(1.4, 0.9, 1.2, (0.13, -0.7, 0.21, 0.08))
    expected = p * (0.17 + (1.4-0.9)*0.06/1.1) + 2*q*(-0.11)
    assert abs(out["direct"] - expected) < 1e-12


def test_radial_null_difference_uses_same_P_factor():
    beta = (0.13, -0.7, 0.21, 0.08)
    p, _ = module.bianchi_terms(1.4, 0.9, 1.2, beta)
    v = module.potential_components(1.4, 0.9, 1.2, beta)
    assert abs((v["l"]-v["t"]) - (1.4-0.9)*p) < 1e-12


def test_audit_marks_dynamical_solution_open():
    result = module.audit()
    assert result["status"].startswith("EXACT_ALGEBRAIC")
    assert any("does not solve" in item for item in result["limits"])

# Regression: retain the x_omega' term in the factorized radial Bianchi identity.
