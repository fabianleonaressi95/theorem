#!/usr/bin/env python3
"""Validate the T257 unified geometric correspondence registry.

Checks that mandatory BG assets are anchored by filename/path, that record
keys are unique, that epistemic labels are controlled, and that pending M4/QH
assets are explicitly marked for recovery rather than silently assumed.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "T257_REGISTRY.json"
ALLOWED = {"PROVED", "EXACT_CERTIFICATE", "NUMERIC", "CONDITIONAL", "OPEN"}
FILE_FIELDS = ("path", "script", "test", "doc", "workflow", "audit")


def iter_assets(registry):
    for module, body in registry["modules"].items():
        for asset in body.get("mandatory_assets", []):
            yield module, asset


def audit_registry(path=REGISTRY):
    registry = json.loads(Path(path).read_text())
    problems = []
    seen = {}
    counts = {"BG": 0, "M4": 0, "QH": 0}
    pending = []
    external = []
    for module, asset in iter_assets(registry):
        counts[module] = counts.get(module, 0) + 1
        key = asset.get("key")
        if not key:
            problems.append(f"missing key in module {module}")
            continue
        if key in seen:
            problems.append(f"duplicate key {key} in {seen[key]} and {module}")
        seen[key] = module
        status = asset.get("status")
        if status in {"PENDING_RECOVERY", "ASSET_ANCHOR_OPEN"}:
            pending.append(key)
        if asset.get("external_branch"):
            external.append(key)
            paths = asset.get("external_paths") or {}
            if not all(paths.get(k) for k in ("theorem", "script", "test")):
                problems.append(f"missing external_paths for {key}")
        for field in FILE_FIELDS:
            rel = asset.get(field)
            if rel and not (ROOT / rel).exists():
                problems.append(f"missing {field} for {key}: {rel}")
        for cand in asset.get("candidate_assets", []):
            if not (ROOT / cand).exists():
                problems.append(f"missing candidate asset for {key}: {cand}")
        ep = asset.get("epistemic")
        if ep is not None and ep not in ALLOWED and ep not in {"TO_REPRODUCE", "TO_RECOVER", "SOURCE_ARTIFACT", "REFERENCE_ONLY", "NUMERIC"}:
            problems.append(f"uncontrolled epistemic label {ep} for {key}")

    bg = registry["modules"]["BG"]
    mandatory_bg = {a["key"] for a in bg["mandatory_assets"]}
    required_bg = {
        "T097-barycentric-kinematic-frank-burgers-law",
        "T098-two-circle-positive-gradient-negative-barycentre-duality",
        "T070-dirichlet-barycentric-phase-moments",
        "T162-q6-barycentric-gradient-lorentzian-lift",
        "T146-dodecahedral-dual-q6-barycentre-spectral-audit",
    }
    missing_required = sorted(required_bg - mandatory_bg)
    if missing_required:
        problems.append(f"missing required BG assets: {missing_required}")

    return {
        "certificate": "t257_registry_validation",
        "registry": str(REGISTRY.relative_to(ROOT)),
        "modules": counts,
        "unique_asset_keys": len(seen),
        "pending_or_anchor_open": pending,
        "external_branch_assets": external,
        "external_inputs": registry.get("external_certified_inputs", {}),
        "problems": problems,
        "verification": {"result": "PASS" if not problems else "FAIL"},
    }


if __name__ == "__main__":
    print(json.dumps(audit_registry(), indent=2, sort_keys=True))
    if audit_registry()["verification"]["result"] != "PASS":
        sys.exit(1)
