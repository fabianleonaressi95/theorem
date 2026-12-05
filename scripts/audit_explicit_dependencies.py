#!/usr/bin/env python3
"""Audit explicitly declared theorem dependencies without mining prose.

Only metadata declarations in the card header are interpreted as dependencies.
Markdown links to theorem cards are resolved by exact path. Bare card IDs are
resolved only when unique; suffixed IDs such as T113-G are matched against
record-key prefixes (T113G-*). Numeric ranges are expanded explicitly.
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
    r"\s*:\*\*\s*(.*)$",
    re.IGNORECASE,
)
PLAIN_DECLARATION_RE = re.compile(
    r"^\s*(?:dependencies|depends on|depends|prerequisites)\s*:\s*(.*)$",
    re.IGNORECASE,
)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+\.md)(?:#[^)]*)?\)")
RANGE_RE = re.compile(
    r"\b((?:MQ-)?T\d{3})\s*[–—-]\s*((?:MQ-)?T\d{3})\b"
)
TOKEN_RE = re.compile(r"\b(?:MQ-T\d{3}|T\d{3}(?:-?[A-Z])?)\b")


def card_id(path: Path) -> str:
    match = CARD_ID_RE.match(path.stem)
    return match.group(1) if match else path.stem.split("-")[0].split("_")[0]


def declared_blocks(text: str) -> list[str]:
    """Return only explicit dependency metadata blocks in the card header."""
    lines = text.splitlines()[:50]
    blocks: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        match = DECLARATION_RE.match(line) or PLAIN_DECLARATION_RE.match(line)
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
            # Metadata continuations are indented or bullet-like; do not
            # consume the first prose paragraph.
            if nxt.startswith((" ", "\t", "- ", "* ")):
                parts.append(nxt.strip())
                i += 1
            else:
                break
        blocks.append(" ".join(parts))
    return blocks


def _range_tokens(block: str) -> set[str]:
    """Return all display IDs explicitly covered by numeric ranges."""
    expanded: set[str] = set()

    def replace_range(match: re.Match[str]) -> str:
        left, right = match.group(1), match.group(2)
        left_prefix, left_num = re.match(r"([A-Z-]+)(\d{3})", left).groups()
        right_prefix, right_num = re.match(r"([A-Z-]+)(\d{3})", right).groups()
        a, b = int(left_num), int(right_num)
        if left_prefix == right_prefix and a <= b and b - a <= 50:
            expanded.update(f"{left_prefix}{n:03d}" for n in range(a, b + 1))
        else:
            expanded.update((left, right))
        return " "

    RANGE_RE.sub(replace_range, block)
    return expanded


def _expand_tokens(block: str) -> list[str]:
    ranges = sorted(_range_tokens(block))

    def remove_range(match: re.Match[str]) -> str:
        return " "

    without_ranges = RANGE_RE.sub(remove_range, block)
    tokens = TOKEN_RE.findall(without_ranges)
    for token in tokens:
        if token not in ranges:
            ranges.append(token)
    return list(dict.fromkeys(ranges))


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


def _resolve_token(token: str, ids: dict[str, list[str]],
                   record_key_paths: dict[str, str]) -> dict[str, object]:
                   record_keys: list[str]) -> dict[str, object]:
    # Explicit letter suffixes in labels (e.g. T113-G) identify the
    # corresponding record-key prefix (T113G-*), not the broad T113 family.
    suffix_match = re.fullmatch(r"(T\d{3})-([A-Z])", token)
    if suffix_match:
        prefix = suffix_match.group(1) + suffix_match.group(2)
        candidates = sorted(k for k in record_key_paths if k.startswith(prefix + "-"))
    elif re.fullmatch(r"T\d{3}[A-Z]", token):
        candidates = sorted(k for k in record_key_paths if k.startswith(token + "-"))
        candidates = sorted(k for k in record_keys if k.startswith(prefix + "-"))
    elif re.fullmatch(r"T\d{3}[A-Z]", token):
        candidates = sorted(k for k in record_keys if k.startswith(token + "-"))
    else:
        candidates = sorted(ids.get(token, []))

    if len(candidates) == 1:
        target = candidates[0]
        if target.startswith("theorems/"):
            return {"token": token, "status": "resolved", "target_path": target}
        # Suffix-aware references resolve through the unique record key to
        # the exact current theorem path.
        return {
            "token": token, "status": "resolved",
            "target_record_key": target,
            "target_path": record_key_paths[target],
        }
        # Candidate values for suffix matches are record keys.
        matches = [p for p in record_keys if p == target]
        return {"token": token, "status": "resolved", "target_record_key": target}
    if len(candidates) > 1:
        if candidates and candidates[0].startswith("theorems/"):
            return {"token": token, "status": "ambiguous", "candidate_paths": candidates}
        return {"token": token, "status": "ambiguous", "candidate_record_keys": candidates}
    return {"token": token, "status": "unresolved", "candidate_paths": []}


def audit_repository() -> dict[str, object]:
    cards = sorted(THEOREMS.rglob("*.md"))
    ids: dict[str, list[str]] = {}
    record_key_paths: dict[str, str] = {}
    for path in cards:
        rel = path.relative_to(ROOT).as_posix()
        ids.setdefault(card_id(path), []).append(rel)
        record_key_paths[path.stem] = rel
    record_keys: list[str] = []
    for path in cards:
        rel = path.relative_to(ROOT).as_posix()
        ids.setdefault(card_id(path), []).append(rel)
        record_keys.append(path.stem)

    records: list[dict[str, object]] = []
    for source in cards:
        rel = source.relative_to(ROOT).as_posix()
        text = source.read_text(encoding="utf-8", errors="replace")
        for block in declared_blocks(text):
            linked, remainder = _linked_targets(block, source)
            for target in linked:
                records.append({
                    "source_path": rel, "declaration": block,
                    "token": target, "status": "resolved",
                    "target_path": target,
                })
            range_tokens = _range_tokens(remainder)
            for token in _expand_tokens(remainder):
                # An explicit inclusive numeric range includes every live
                # card carrying that ID, including duplicate-ID siblings.
                # A standalone bare ID remains ambiguous when it has >1 path.
                candidates = sorted(ids.get(token, []))
                if token in range_tokens and len(candidates) > 1:
                    for target in candidates:
                        records.append({
                            "source_path": rel, "declaration": block,
                            "token": token, "status": "resolved",
                            "target_path": target, "range_expansion": True,
                        })
                else:
                    records.append({
                        "source_path": rel, "declaration": block,
                        **_resolve_token(token, ids, record_key_paths),
                        **_resolve_token(token, ids, record_keys),
                    })

    # Deduplicate identical source-to-target declarations, preserving source
    # context for each declaration.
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
