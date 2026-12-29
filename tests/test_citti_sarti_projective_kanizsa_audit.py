import importlib.util
from pathlib import Path
import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "citti_sarti_projective_kanizsa_audit.py"
spec = importlib.util.spec_from_file_location("audit", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def test_algebraic_regressions():
    r = audit.algebraic_regressions()
    assert r["discrete_adjoint_residual"] < 1e-10
    assert r["projective_sign_invariance_residual"] < 1e-10
    assert r["oriented_sign_identity_residual"] < 1e-10
    assert r["projective_coupling_gradient_relative_residual"] < 1e-7


def test_parametric_stimuli_change_with_misalignment():
    for shape in ("square", "diamond"):
        a = audit.make_kanizsa(64, shape, 0)
        b = audit.make_kanizsa(64, shape, 6)
        c = audit.make_kanizsa(64, shape, 12)
        assert np.any(a != b)
        assert np.any(b != c)


def test_projective_solution_is_sign_invariant():
    image = audit.make_kanizsa(32, "square", 6)
    plus = audit.solve_one(image, "projective", 1.0, maxiter=200)["u"]
    minus = audit.solve_one(image, "projective", -1.0, maxiter=200)["u"]
    assert np.linalg.norm(plus-minus) / np.linalg.norm(plus) < 1e-9


def test_oriented_solution_is_sign_sensitive():
    image = audit.make_kanizsa(32, "square", 6)
    plus = audit.solve_one(image, "oriented", 1.0, maxiter=200)["u"]
    minus = audit.solve_one(image, "oriented", -1.0, maxiter=200)["u"]
    assert np.linalg.norm(plus-minus) / np.linalg.norm(plus) > 1e-3
