import csv
import math
import pytest
from src.q6_gazebasevr import read_vergence_csv

FIELDS = ["n", "lx", "ly", "rx", "ry", "zT", "clx", "cly", "clz", "crx", "cry", "crz"]

def _write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def _row(**overrides):
    row = dict(n="0", lx="-4", ly="0.5", rx="4", ry="-0.5", zT="0.4433",
        clx="0.031", cly="0", clz="0", crx="-0.031", cry="0", crz="0")
    row.update(overrides)
    return row

def test_reads_real_schema_converts_degrees_and_encodes_q6(tmp_path):
    path = tmp_path / "S_r001_S1_1_VRG.csv"
    _write(path, [_row(), _row(n="4", lx="-3", rx="3")])
    samples, audit = read_vergence_csv(path)
    assert len(samples) == 2
    assert samples[0].left_rad[0] == pytest.approx(math.radians(-4))
    assert samples[0].measured_disparity_rad[0] == pytest.approx(math.radians(8))
    assert samples[0].interocular_distance_m == pytest.approx(0.062)
    assert samples[0].ideal_stimulus_vergence_rad > 0
    assert 0 <= samples[0].q6_index < 64
    assert audit.rows_total == 2 and audit.rows_valid == 2
    assert audit.timestamp_monotonic

def test_rejects_nonfinite_and_invalid_geometry(tmp_path):
    path = tmp_path / "S_r001_S1_1_VRG.csv"
    _write(path, [_row(lx="NaN"), _row(zT="0"), _row(n="3")])
    samples, audit = read_vergence_csv(path)
    assert len(samples) == 1
    assert audit.rows_rejected_nonfinite == 1
    assert audit.rows_rejected_invalid_geometry == 1

def test_rejects_non_vergence_task(tmp_path):
    path = tmp_path / "S_r001_S1_3_VID.csv"
    _write(path, [_row()])
    with pytest.raises(ValueError, match="VRG"):
        read_vergence_csv(path)

def test_rejects_missing_columns(tmp_path):
    path = tmp_path / "S_r001_S1_1_VRG.csv"
    path.write_text("n,lx,ly\n0,0,0\n", encoding="utf-8")
    with pytest.raises(ValueError, match="missing documented"):
        read_vergence_csv(path)
