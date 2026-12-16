"""Strict, dependency-free ingestion of public GazeBaseVR vergence CSVs.

Only documented columns are converted. This module records provenance and
quality; it does not infer clinical fusion classes or perceived depth.
"""
from __future__ import annotations
import csv
import math
from dataclasses import dataclass
from pathlib import Path
from src.q6_d6_binocular import CANONICAL_ZONE_EDGES, observe_binocular_angles

REQUIRED = ("n", "lx", "ly", "rx", "ry", "zT", "clx", "cly", "clz", "crx", "cry", "crz")
DEG_TO_RAD = math.pi / 180.0

@dataclass(frozen=True)
class GazeBaseVRSample:
    timestamp_ms: float
    left_deg: tuple[float, float]
    right_deg: tuple[float, float]
    left_rad: tuple[float, float]
    right_rad: tuple[float, float]
    measured_disparity_rad: tuple[float, float]
    q6_index: int
    q6_sector: str
    stimulus_depth_m: float
    interocular_distance_m: float
    ideal_stimulus_vergence_rad: float

@dataclass(frozen=True)
class GazeBaseVRFileAudit:
    path: str
    rows_total: int
    rows_valid: int
    rows_rejected_nonfinite: int
    rows_rejected_invalid_geometry: int
    q6_states_observed: int
    sector_counts: dict[str, int]
    timestamp_monotonic: bool

def _number(row: dict[str, str], key: str) -> float:
    try:
        return float(row[key])
    except (KeyError, TypeError, ValueError):
        return math.nan

def read_vergence_csv(path: str | Path) -> tuple[list[GazeBaseVRSample], GazeBaseVRFileAudit]:
    """Read one GazeBaseVR VRG CSV; angles are degrees, time is milliseconds."""
    source = Path(path)
    if "VRG" not in source.stem.upper():
        raise ValueError("only GazeBaseVR vergence-task (VRG) files are accepted")
    samples: list[GazeBaseVRSample] = []
    total = rejected_nonfinite = rejected_geometry = 0
    states: set[int] = set()
    sectors = {"1": 0, "7_L": 0, "7_R": 0, "49": 0}
    timestamps: list[float] = []
    with source.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("CSV has no header")
        missing = [key for key in REQUIRED if key not in reader.fieldnames]
        if missing:
            raise ValueError("missing documented GazeBaseVR columns: " + ", ".join(missing))
        for row in reader:
            total += 1
            values = {key: _number(row, key) for key in REQUIRED}
            if not all(math.isfinite(value) for value in values.values()):
                rejected_nonfinite += 1
                continue
            ipd = math.sqrt((values["clx"]-values["crx"])**2
                + (values["cly"]-values["cry"])**2 + (values["clz"]-values["crz"])**2)
            depth = values["zT"]
            if ipd <= 0.0 or depth <= 0.0:
                rejected_geometry += 1
                continue
            left_deg = (values["lx"], values["ly"])
            right_deg = (values["rx"], values["ry"])
            left_rad = tuple(v*DEG_TO_RAD for v in left_deg)
            right_rad = tuple(v*DEG_TO_RAD for v in right_deg)
            obs = observe_binocular_angles(left_rad[0], left_rad[1],
                right_rad[0], right_rad[1], CANONICAL_ZONE_EDGES)
            disparity = (right_rad[0]-left_rad[0], right_rad[1]-left_rad[1])
            ideal = 2.0*math.atan2(ipd/2.0, depth)
            samples.append(GazeBaseVRSample(values["n"], left_deg, right_deg,
                left_rad, right_rad, disparity, obs.q6_index, obs.sector,
                depth, ipd, ideal))
            timestamps.append(values["n"])
            states.add(obs.q6_index)
            sectors[obs.sector] += 1
    monotonic = all(a <= b for a, b in zip(timestamps, timestamps[1:]))
    audit = GazeBaseVRFileAudit(source.name, total, len(samples),
        rejected_nonfinite, rejected_geometry, len(states), sectors, monotonic)
    return samples, audit

def audit_directory(directory: str | Path) -> dict:
    """Audit local VRG CSVs without downloading or exporting participant data."""
    root = Path(directory)
    paths = sorted(root.glob("S_*_VRG.csv"))
    if not paths:
        paths = sorted(root.rglob("S_*_VRG.csv"))
    if not paths:
        raise FileNotFoundError(f"no S_*_VRG.csv files found under {root}")
    audits = [read_vergence_csv(path)[1] for path in paths]
    total = sum(item.rows_total for item in audits)
    valid = sum(item.rows_valid for item in audits)
    return {"dataset": "GazeBaseVR", "task": "VRG",
        "status": "REAL_DATA_INGESTION_AUDIT_ONLY", "files": len(audits),
        "rows_total": total, "rows_valid": valid,
        "valid_fraction": valid/total if total else 0.0,
        "q6_partition": [1, 7, 7, 49],
        "recordings": [item.__dict__ for item in audits],
        "interpretation_limits": {
            "human_eye_tracking": "PUBLIC_DEIDENTIFIED_DATA",
            "stimulus_depth": "EXPERIMENTAL_TARGET_DEPTH_NOT_PERCEIVED_DEPTH",
            "ideal_vergence": "GEOMETRIC_STIMULUS_REFERENCE_NOT_MEASURED_PERCEPTION",
            "fusion_classes": "NOT_INFERRED", "clinical_or_physiological_claim": "NOT_MADE",
            "forman_increment": "NOT_TESTED_BY_INGESTION_AUDIT"}}
