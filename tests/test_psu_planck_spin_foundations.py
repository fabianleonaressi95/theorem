import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "audits" / "psu_planck_spin_foundations.py"

def test_planck_spin_foundations_audit_runs(capsys):
    spec = importlib.util.spec_from_file_location("psu_planck_spin_foundations", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = capsys.readouterr().out
    assert "r_s(m_P)/ell_P = 2.000000000000000" in out
    assert "r_s(m_P/2)/ell_P = 1.000000000000000" in out
    assert "adjoint checks = PASS" in out

def test_planck_mass_radius_identities():
    import math
    hbar, G, c = 1.054571817e-34, 6.67430e-11, 299792458.0
    lp = math.sqrt(hbar * G / c**3)
    mp = math.sqrt(hbar * c / G)
    assert math.isclose(2*G*mp/c**2, 2*lp, rel_tol=2e-15)
    assert math.isclose(2*G*(mp/2)/c**2, lp, rel_tol=2e-15)
