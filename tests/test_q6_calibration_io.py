import io

import numpy as np
import pytest

from audits.q6_calibration_io import load_q6_calibration_csv


P = np.array([
    [0.030, 0.011, 0.007, 0.004, 0.002, 0.001],
    [0.002, 0.040, 0.009, 0.003, 0.006, 0.0015],
    [0.004, 0.003, 0.050, 0.008, 0.0025, 0.006],
])
ORIGIN = np.array([0.12, -0.08, 0.03])
ANCHORS = np.vstack((np.zeros(6), np.eye(6)))
POSITIONS = ANCHORS @ P.T + ORIGIN
HEADER = "q0,q1,q2,q3,q4,q5,x_m,y_m,z_m"


def csv_text():
    rows = [HEADER]
    for q, r in zip(ANCHORS, POSITIONS):
        rows.append(",".join(str(v) for v in [*q, *r]))
    return "\n".join(rows) + "\n"


def test_csv_loader_recovers_affine_calibration_and_records_units():
    result = load_q6_calibration_csv(io.StringIO(csv_text()))
    np.testing.assert_allclose(result["projection_m"], P, atol=1e-14)
    np.testing.assert_allclose(result["origin_m"], ORIGIN, atol=1e-14)
    assert result["design_rank"] == 7
    assert result["anchor_count"] == 7
    assert result["measurement_units"] == "metres"
    assert result["calibration_input_format"] == "CSV"


def test_csv_loader_rejects_missing_columns_and_nonbinary_vertices():
    with pytest.raises(ValueError, match="missing required columns"):
        load_q6_calibration_csv(io.StringIO("q0,q1,x_m,y_m,z_m\n"))
    bad = csv_text().replace("1.0,0.0,0.0,0.0,0.0,0.0", "2.0,0.0,0.0,0.0,0.0,0.0", 1)
    with pytest.raises(ValueError, match="binary"):
        load_q6_calibration_csv(io.StringIO(bad))


def test_csv_loader_rejects_blank_measurements_and_nonfinite_values():
    lines = csv_text().splitlines()
    fields = lines[1].split(",")
    fields[-1] = ""
    lines[1] = ",".join(fields)
    with pytest.raises(ValueError, match="missing value"):
        load_q6_calibration_csv(io.StringIO("\n".join(lines)))

    lines = csv_text().splitlines()
    fields = lines[1].split(",")
    fields[-1] = "nan"
    lines[1] = ",".join(fields)
    with pytest.raises(ValueError, match="finite"):
        load_q6_calibration_csv(io.StringIO("\n".join(lines)))


def test_csv_loader_rejects_rank_deficient_and_duplicate_anchor_sets():
    lines = csv_text().splitlines()
    with pytest.raises(ValueError, match="rank"):
        load_q6_calibration_csv(io.StringIO("\n".join(lines[:7]) + "\n"))
    duplicate = lines + [lines[1]]
    with pytest.raises(ValueError, match="unique"):
        load_q6_calibration_csv(io.StringIO("\n".join(duplicate) + "\n"))


def test_csv_loader_rejects_extra_fields_and_duplicate_headers():
    lines = csv_text().splitlines()
    lines[1] += ",unexpected"
    with pytest.raises(ValueError, match="extra fields"):
        load_q6_calibration_csv(io.StringIO("\n".join(lines)))
    with pytest.raises(ValueError, match="duplicate column"):
        load_q6_calibration_csv(io.StringIO(HEADER + ",q0\n"))
