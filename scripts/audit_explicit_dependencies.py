#!/usr/bin/env python3
"""Audit explicit theorem dependency metadata without mining prose.

Only declarations in the first 50 lines of a card are parsed. Markdown links
resolve to exact paths; bare IDs resolve only when unique; suffixed IDs such
as T113-G resolve through the unique T113G-* record key. Numeric ranges are
expanded inclusively and duplicate-ID members are retained as separate paths.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEOREMS = ROOT / "theorems"

CARD_ID_RE = re.compile(
    r"^(T\d{3}[A-Z]?|S\d{3}|B\d+-B\d+|C60[A-Z0-9_]*|EQC[-A-Z0-9]*|"
    r"TSMR-[A-Z0-9]+|MQ-T\d{3}|MQM?-?\d*|Q\d|FACTOR[A-Z_]*)"
)
DECLARATION_RE = re.compile(
    r"^\s*\*\*(?:dependencies|depends on|depends|base|prerequisites|parent)"
    r"\s*:\*\*\s*(.*)$", re.IGNORECASE
)
PLAIN_DECLARATION_RE = re.compile(
    r"^\s*(?:dependencies|depends on|depends|prerequisites)\s*:\s*(.*)$",
    re.IGNORECASE
)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+\.md)(?:#[^)]*)?\)")
RANGE_RE = re.compile(r"\b((?:MQ-)?T\d{3})\s*[–—-]\s*((?:MQ-)?T\d{3})\b")
TOKEN_RE = re.compile(r"\b(?:MQ-T\d{3}|T\d{3}(?:-?[A-Z])?)\b")


def card_id(path: Path) -> str:
    match = CARD_ID_RE.match(path.stem)
    return match.group(1) if match else path.stem.split("-")[0].split("_")[0]


def declared_blocks(text: str) -> list[str]:
    lines = text.splitlines()[:50]
    blocks: list[str] = []
    i = 0
    while i < len(lines):
        match = DECLARATION_RE.match(lines[i]) or PLAIN_DECLARATION_RE.match(lines[i])
        if not match:
            i += 1
            continue
        parts = [match.group(1)]
        i += 1
        while i < len(lines):
            nxt = lines[i]
            if not nxt.strip() or nxt.lstrip().startswith("#"):
                break
            if DECLARATION_RE.match(nxt) or PLAIN_DECLARATION_RE.match(nxt):
                break
            if nxt.startswith((" ", "\t", "- ", "* ")):
                parts.append(nxt.strip())
                i += 1
            else:
                break
        blocks.append(" ".join(parts))
    return blocks


def _range_tokens(block: str) -> set[str]:
    expanded: set[str] = set()

    def replace_range(match: re.Match[str]) -> str:
        left, right = match.group(1), match.group(2)
        lm = re.match(r"([A-Z-]+)(\d{3})", left)
        rm = re.match(r"([A-Z-]+)(\d{3})", right)
        assert lm and rm
        lp, ln = lm.groups()
        rp, rn = rm.groups()
        a, b = int(ln), int(rn)
        if lp == rp and a <= b and b - a <= 50:
            expanded.update(f"{lp}{n:03d}" for n in range(a, b + 1))
        else:
            expanded.update((left, right))
        return " "

    RANGE_RE.sub(replace_range, block)
    return expanded


def _expand_tokens(block: str) -> list[str]:
    range_ids = _range_tokens(block)
    without_ranges = RANGE_RE.sub(" ", block)
    result = sorted(range_ids)
    for token in TOKEN_RE.findall(without_ranges):
        if token not in result:
            result.append(token)
    return result


def _linked_targets(block: str, source: Path) -> tuple[list[str], str]:
    targets: list[str] = []

    def replace_link(match: re.Match[str]) -> str:
        href = match.group(1).split("#", 1)[0]
        candidate = (source.parent / href).resolve()
        try:
            rel = candidate.relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            return " "
        if rel.startswith("theorems/") and candidate.is_file():
            targets.append(rel)
        return " "

    remainder = LINK_RE.sub(replace_link, block)
    return list(dict.fromkeys(targets)), remainder


def _resolve_token(
    token: str,
    ids: dict[str, list[str]],
    record_key_paths: dict[str, str],
) -> dict[str, object]:
    suffix = re.fullmatch(r"(T\d{3})-([A-Z])", token)
    compact_suffix = re.fullmatch(r"T\d{3}[A-Z]", token)
    if suffix:
        prefix = suffix.group(1) + suffix.group(2)
        candidates = sorted(path for key, path in record_key_paths.items()
                            if key.startswith(prefix + "-"))
    elif compact_suffix:
        candidates = sorted(path for key, path in record_key_paths.items()
                            if key.startswith(token + "-"))
    record_key_paths: dict[str, str] | list[str],
) -> dict[str, object]:
    # Explicit letter suffixes in labels (e.g. T113-G) identify the
    # corresponding record-key prefix (T113G-*), not the broad T113 family.
    # Accept a path map in production and a key list in the focused unit tests.
    if isinstance(record_key_paths, dict):
        key_paths = record_key_paths
        record_keys = list(record_key_paths)
    else:
        key_paths = {}
        record_keys = list(record_key_paths)

    suffix_match = re.fullmatch(r"(T\d{3})-([A-Z])", token)
    if suffix_match:
        prefix = suffix_match.group(1) + suffix_match.group(2)
        candidates = sorted(k for k in record_keys if k.startswith(prefix + "-"))
    elif re.fullmatch(r"T\d{3}[A-Z]", token):
        candidates = sorted(k for k in record_keys if k.startswith(token + "-"))
    else:
        candidates = sorted(set(ids.get(token, [])))

    if len(candidates) == 1:
        return {"token": token, "status": "resolved", "target_path": candidates[0]}
        target = candidates[0]
        if target.startswith("theorems/"):
            return {"token": token, "status": "resolved", "target_path": target}
        result: dict[str, object] = {
            "token": token, "status": "resolved", "target_record_key": target,
        }
        if target in key_paths:
            result["target_path"] = key_paths[target]
        return result
    if len(candidates) > 1:
        return {"token": token, "status": "ambiguous", "candidate_paths": candidates}
    return {"token": token, "status": "unresolved", "candidate_paths": []}


def audit_repository() -> dict[str, object]:
    cards = sorted(THEOREMS.rglob("*.md"))
    ids: dict[str, list[str]] = {}
    record_key_paths: dict[str, str] = {}
    for path in cards:
        rel = path.relative_to(ROOT).as_posix()
        ids.setdefault(card_id(path), []).append(rel)
        record_key_paths[path.stem] = rel
    record_keys = [path.stem for path in cards]

    records: list[dict[str, object]] = []
    for source in cards:
        rel = source.relative_to(ROOT).as_posix()
        source_text = source.read_text(encoding="utf-8", errors="replace")
        for block in declared_blocks(source_text):
            linked, remainder = _linked_targets(block, source)
            for target in linked:
                records.append({
                    "source_path": rel, "declaration": block, "token": target,
                    "status": "resolved", "target_path": target,
                })
            range_ids = _range_tokens(remainder)
            for token in _expand_tokens(remainder):
                candidates = sorted(set(ids.get(token, [])))
                if token in range_ids and len(candidates) > 1:
                    for target in candidates:
                        records.append({
                            "source_path": rel, "declaration": block, "token": token,
                            "status": "resolved", "target_path": target,
                            "range_expansion": True,
                        })
                else:
                    records.append({
                        "source_path": rel, "declaration": block,
                        **_resolve_token(token, ids, record_key_paths),
                    })

    resolved = [r for r in records if r["status"] == "resolved"]
    ambiguous = [r for r in records if r["status"] == "ambiguous"]
    unresolved = [r for r in records if r["status"] == "unresolved"]
    return {
        "source": "theorems/**/*.md explicit header metadata only",
        "cards_scanned": len(cards),
        "declaration_references": len(records),
        "resolved_references": len(resolved),
        "ambiguous_references": len(ambiguous),
        "unresolved_references": len(unresolved),
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the full JSON audit")
    parser.add_argument("--summary", action="store_true", help="print counts only")
    args = parser.parse_args()
    result = audit_repository()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if args.summary or not args.output:
        print(
            "cards={cards_scanned} declarations={declaration_references} "
            "resolved={resolved_references} ambiguous={ambiguous_references} "
            "unresolved={unresolved_references}".format(**result)
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
