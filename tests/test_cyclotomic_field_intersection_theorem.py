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
