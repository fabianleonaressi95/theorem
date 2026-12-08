import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "audits" / "psu_polar_charge_q6_exchange.py"

def test_polar_charge_q6_exchange_audit(capsys):
    spec = importlib.util.spec_from_file_location("psu_polar_charge_q6_exchange", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = capsys.readouterr().out
    assert "Complement pairs: 32" in out
    assert "Complement projector ranks: 32 32" in out
    assert "Integer transfer conservation and delta-charge: PASS" in out
    assert "Planck factor-two normalization: PASS" in out
