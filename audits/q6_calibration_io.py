"""Strict CSV ingestion for measured Q6-to-3D calibration anchors.

CSV coordinates are explicitly expressed in metres by the required x_m/y_m/z_m
column names. The loader never fills missing measurements or synthesizes anchors.
"""
from __future__ import annotations

import csv
import os

import numpy as np

from audits.q6_calibrated_embedding import fit_q6_affine_embedding


_REQUIRED_COLUMNS = ("q0", "q1", "q2", "q3", "q4", "q5", "x_m", "y_m", "z_m")


def load_q6_calibration_csv(
    source,
    *,
    max_condition=1.0e10,
    rank_tolerance=None,
):
    """Load measured binary Q6 anchors from a CSV path or text stream.

    Required columns: q0..q5 (binary vertex coordinates) and x_m,y_m,z_m
    (measured Cartesian coordinates in metres). At least seven unique,
    affinely independent vertices are required by the affine fit.

    Returns the ordinary fit_q6_affine_embedding result plus source metadata.
    """
    close_after = False
    if hasattr(source, "read"):
        stream = source
        source_name = getattr(source, "name", "<text stream>")
    else:
        stream = open(os.fspath(source), "r", encoding="utf-8-sig", newline="")
        source_name = os.fspath(source)
        close_after = True

    try:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise ValueError("calibration CSV is empty or has no header")
        if len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("calibration CSV contains duplicate column names")
        missing = [name for name in _REQUIRED_COLUMNS if name not in reader.fieldnames]
        if missing:
            raise ValueError(
                "calibration CSV missing required columns: " + ", ".join(missing)
            )

        anchors = []
        positions = []
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"calibration CSV line {line_number} has extra fields")
            if all(value is None or not value.strip() for value in row.values()):
                continue
            values = []
            for name in _REQUIRED_COLUMNS:
                raw = row.get(name)
                if raw is None or not raw.strip():
                    raise ValueError(
                        f"calibration CSV line {line_number}: missing value for {name}"
                    )
                try:
                    value = float(raw)
                except (TypeError, ValueError) as exc:
                    raise ValueError(
                        f"calibration CSV line {line_number}: {name} must be numeric"
                    ) from exc
                if not np.isfinite(value):
                    raise ValueError(
                        f"calibration CSV line {line_number}: {name} must be finite"
                    )
                values.append(value)
            q = values[:6]
            if any(value not in (0.0, 1.0) for value in q):
                raise ValueError(
                    f"calibration CSV line {line_number}: q0..q5 must be binary 0/1"
                )
            anchors.append(q)
            positions.append(values[6:9])
    finally:
        if close_after:
            stream.close()

    if not anchors:
        raise ValueError("calibration CSV contains no measurement rows")

    calibration = fit_q6_affine_embedding(
        np.asarray(anchors, dtype=float),
        np.asarray(positions, dtype=float),
        max_condition=max_condition,
        rank_tolerance=rank_tolerance,
    )
    calibration.update({
        "calibration_source": str(source_name),
        "calibration_input_format": "CSV",
        "calibration_coordinate_columns": list(_REQUIRED_COLUMNS[:6]),
        "measurement_coordinate_columns": ["x_m", "y_m", "z_m"],
        "measurement_units": "metres",
    })
    return calibration
