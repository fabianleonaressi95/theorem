import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "audits" / "psu_spinorial_polar_transfer.py"

def test_spinorial_polar_transfer_audit(capsys):
    spec = importlib.util.spec_from_file_location("psu_spinorial_polar_transfer", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = capsys.readouterr().out
    assert "B^2 = I and {B,Z_sheet} = 0: PASS" in out
    assert "Integer transfer conservation and relative shift: PASS" in out
    assert "Q6 complement pairs and 1+7+7+49: PASS" in out
