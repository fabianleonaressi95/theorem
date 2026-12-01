from pathlib import Path
import runpy


def test_cyclotomic_field_intersection_theorem(capsys):
    root = Path(__file__).resolve().parents[1]
    runpy.run_path(str(root / "audits" / "cyclotomic_field_intersection_theorem.py"))
    output = capsys.readouterr().out
    assert "K5 intersect K7 = Q" in output
    assert "K5 intersect Q(zeta_24) = Q" in output
    assert "K7 intersect Q(zeta_24) = Q(sqrt(3))" in output
    assert "K5 K7 intersect Q(zeta_24) = Q(sqrt(3))" in output
    assert "[K5 K7 Q(zeta_24) : Q] = 96" in output
    assert "K13 intersects K5, K7, F24 and K5*K7*F24 trivially" in output
    assert "[K5 K7 K13 Q(zeta_24) : Q] = 384" in output


def test_q13_exact_gauss_phase(capsys):
    root = Path(__file__).resolve().parents[1]
    runpy.run_path(str(root / "audits" / "gauss_root_number_cayley_q13.py"))
    output = capsys.readouterr().out
    assert "MINPOLY: X^4 - 6 X^3 - 6 X^2 + 6 X + 1" in output
    assert "GALOIS: C4; unique quadratic subfield Q(sqrt(13))" in output
    assert "CONDUCTOR: 52" in output
