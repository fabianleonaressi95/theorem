#!/usr/bin/env python3
"""GazeBaseVR archive provenance + machine-readable inventory.

Issue #1424 block 1-2. Verifies the downloaded archive WITHOUT
extracting it into the repository:

  - byte size, SHA-256, MD5 (compared to the official Figshare
    record DOI 10.6084/m9.figshare.21308391, Lohr et al., Sci Data
    2023, DOI 10.1038/s41597-023-02075-5);
  - zip integrity (central directory + optional full CRC pass);
  - member inventory parsed from filenames only: recordings,
    subject keys, sessions, task codes;
  - participant_details.xlsx: COUNTS ONLY (rows, unique
    participant ids, recording rounds) -- no demographic or
    health fields are exported;
  - schema check of CSV headers against the published data
    dictionary (16 columns);
  - optional sampled scan (--sample-scan N): per-member row
    counts, timestamp spacing and NaN fractions, aggregate only.

No participant-level data leaves this script: outputs are counts,
aggregate statistics and hashes.

Usage:
  python3 scripts/audit_gazebasevr_inventory.py \
      --zip ~/Scaricati/gazebasevr.zip \
      --out audits/GAZEBASEVR_INVENTORY.json \
      [--full-integrity] [--sample-scan 24] [--hash]
"""
import argparse
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT_DEFAULT = REPO / "audits" / "GAZEBASEVR_INVENTORY.json"

# Official Figshare record (version 2, posted 2023-01-14).
FIGSHARE_DOI = "10.6084/m9.figshare.21308391"
PAPER_DOI = "10.1038/s41597-023-02075-5"
OFFICIAL_MD5 = "048c04b00fd64347375cc8d37b451a22"
EXPECTED_COLUMNS = ["n", "x", "y", "lx", "ly", "rx", "ry",
                    "xT", "yT", "zT", "clx", "cly", "clz",
                    "crx", "cry", "crz"]
TASK_CODE = {"1": "VRG", "2": "PUR", "3": "VID", "4": "TEX",
             "5": "RAN"}
MEMBER_RE = re.compile(
    r"^data/S_(\d+)_S(\d+)_(\d+)_([A-Z]+)\.csv$")


def hash_file(path, algo, chunk=1 << 22):
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def parse_member(name):
    m = MEMBER_RE.match(name)
    if not m:
        return None
    idpart, session, tasknum, code = m.groups()
    # S_<round><subject:03d>_S<session>_<tasknum>_<CODE>.csv
    # e.g. S_1002 -> round 1, subject 002 ; S_3458 -> round 3, 458
    return {"idpart": idpart, "round": int(idpart[0]),
            "subject": int(idpart[1:]), "session": int(session),
            "tasknum": int(tasknum), "task": TASK_CODE.get(tasknum,
                                                         code)}


def inventory_members(zf):
    members = [i.filename for i in zf.infolist()
               if i.filename.endswith(".csv")]
    parsed = [parse_member(n) for n in members]
    bad = [n for n, p in zip(members, parsed) if p is None]
    subjects = sorted({(p["round"], p["subject"]) for p in parsed})
    recs = Counter((p["task"], p["session"]) for p in parsed)
    per_subject = Counter((p["round"], p["subject"]) for p in parsed)
    return {
        "n_csv_members": len(members),
        "unparseable_names": bad[:10],
        "n_unparseable": len(bad),
        "n_subject_round_keys": len(subjects),
        "subject_recordings_min": min(per_subject.values()),
        "subject_recordings_max": max(per_subject.values()),
        "recordings_by_task_session": {
            f"{t}_S{s}": recs[(t, s)]
            for (t, s) in sorted(recs)},
        "n_xlsx_members": sum(1 for i in zf.infolist()
                              if i.filename.endswith(".xlsx")),
    }


def xlsx_counts(zf):
    """Counts only -- demographics are never exported."""
    try:
        import openpyxl
    except ImportError:
        return {"status": "openpyxl_not_available"}
    name = next(i.filename for i in zf.infolist()
                if i.filename.endswith(".xlsx"))
    wb = openpyxl.load_workbook(io.BytesIO(zf.read(name)),
                                read_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    header = next(rows)
    idx_pid = header.index("Participant ID")
    idx_round = header.index("Recording round")
    pids, rounds = set(), Counter()
    n = 0
    for row in rows:
        n += 1
        pids.add(row[idx_pid])
        rounds[row[idx_round]] += 1
    return {"data_rows": n, "unique_participant_ids": len(pids),
            "recording_rounds": {str(k): v
                                 for k, v in sorted(rounds.items())},
            "columns": len(header),
            "note": "counts only; no demographic/health fields "
                    "exported"}


def schema_check(zf, members_parsed, n=5):
    """Verify CSV header of a deterministic sample of members."""
    sample = members_parsed[::max(1, len(members_parsed) // n)][:n]
    out = []
    for name, p in sample:
        with zf.open(name) as fh:
            header = fh.readline().decode().strip().split(",")
        out.append({"member": name.split("/")[-1],
                    "task": p["task"],
                    "columns_match_dictionary":
                        header == EXPECTED_COLUMNS})
    return out


def sample_scan(zf, members, n, seed=20261216):
    """Aggregate per-member stats on a seeded sample (no IDs out)."""
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(members), size=min(n, len(members)),
                     replace=False)
    rows_out = []
    for i in sorted(idx):
        name = members[i]
        p = parse_member(name)
        try:
            with zf.open(name) as fh:
                data = np.loadtxt(fh, delimiter=",", skiprows=1,
                                  ndmin=2)
        except Exception as exc:  # record, do not crash inventory
            rows_out.append({"member": name.split("/")[-1],
                             "error": str(exc)[:120]})
            continue
        ncol = data.shape[1]
        t = data[:, 0]
        dt = np.diff(t)
        gaze_cols = [3, 4, 5, 6]  # lx,ly,rx,ry
        nan_frac = float(np.isnan(data[:, gaze_cols]).mean())
        rows_out.append({
            "member": name.split("/")[-1], "task": p["task"],
            "rows": int(data.shape[0]),
            "dt_median_ms": float(np.median(dt)),
            "dt_p01_ms": float(np.percentile(dt, 1)),
            "dt_p99_ms": float(np.percentile(dt, 99)),
            "monotone": bool((dt > 0).all()),
            "gaze_nan_fraction": nan_frac,
            "n_cols": int(ncol)})
    return rows_out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--out", default=str(OUT_DEFAULT))
    ap.add_argument("--hash", action="store_true",
                    help="compute SHA-256 (slow on multi-GB)")
    ap.add_argument("--md5", action="store_true",
                    help="compute MD5 for Figshare comparison")
    ap.add_argument("--full-integrity", action="store_true",
                    help="CRC-check every member (reads all data)")
    ap.add_argument("--sample-scan", type=int, default=0)
    args = ap.parse_args()

    zpath = Path(args.zip).expanduser()
    size = zpath.stat().st_size
    result = {
        "audit": "GAZEBASEVR_INVENTORY",
        "provenance": {
            "local_path": str(zpath),
            "bytes": size,
            "figshare_doi": FIGSHARE_DOI,
            "paper_doi": PAPER_DOI,
            "official_md5_figshare": OFFICIAL_MD5,
            "official_md5_match": None,
            "sha256": None,
            "md5": None,
        },
        "integrity": {},
    }
    if args.hash:
        result["provenance"]["sha256"] = hash_file(zpath, "sha256")
    if args.md5:
        result["provenance"]["md5"] = hash_file(zpath, "md5")
        result["provenance"]["official_md5_match"] = (
            result["provenance"]["md5"] == OFFICIAL_MD5)

    with zipfile.ZipFile(zpath) as zf:
        names = zf.namelist()
        result["integrity"]["n_entries"] = len(names)
        result["integrity"]["has_zip64"] = any(
            i.file_size > 0xFFFFFFFF for i in zf.infolist())
        if args.full_integrity:
            bad = zf.testzip()
            result["integrity"]["full_crc_check"] = (
                "PASS" if bad is None else f"FAIL:{bad}")
        else:
            result["integrity"]["full_crc_check"] = "SKIPPED"
        members = [i.filename for i in zf.infolist()
                   if i.filename.endswith(".csv")]
        parsed = [parse_member(n) for n in members]
        result["inventory"] = inventory_members(zf)
        result["xlsx"] = xlsx_counts(zf)
        result["schema_check"] = schema_check(
            zf, list(zip(members, parsed)))
        if args.sample_scan:
            result["sample_scan"] = sample_scan(zf, members,
                                                args.sample_scan)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2))
    print(json.dumps({"out": str(out),
                      "csv_members":
                          result["inventory"]["n_csv_members"],
                      "subject_round_keys":
                          result["inventory"]["n_subject_round_keys"],
                      "md5_match":
                          result["provenance"]["official_md5_match"],
                      "crc": result["integrity"]["full_crc_check"]},
                     indent=2))


if __name__ == "__main__":
    sys.exit(main())
