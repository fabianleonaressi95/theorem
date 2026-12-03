"""Generate per-node provenance for the unified theorem graph (issue #402).

Reads docs/UNIFIED_THEOREM_EDGES.json and emits
docs/UNIFIED_THEOREM_NODE_PROVENANCE.json with, for every node:
  - id, kind, repository, path, topic_hub (copied)
  - path_exists_in_checkout (bool)
  - record_status_line (first 'Status:' line for theorem-record cards)
  - provenance_class: VERIFIED-RECORD / INDEX-ONLY / EXTERNAL-REPO

Conversation-level provenance (ChatGPT session, date, user-supplied vs
independently verified) is NOT machine-derivable; it is recorded in
research/THEOREM_402_GRAPH_EXPANSION_STATUS.md and remains an open item.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT / "docs" / "UNIFIED_THEOREM_EDGES.json"
OUT = ROOT / "docs" / "UNIFIED_THEOREM_NODE_PROVENANCE.json"

STATUS_RE = re.compile(r"^\*\*Status:\*\*\s*(.+)$", re.M)


def status_line(path: Path) -> str | None:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    m = STATUS_RE.search(text)
    return m.group(1).strip()[:400] if m else None


def main() -> None:
    graph = json.loads(REG.read_text())
    nodes = []
    missing = []
    for node in graph["nodes"]:
        path = node.get("path")
        exists = bool(path) and (ROOT / path).exists()
        if path and not exists:
            missing.append(path)
        entry = {
            "id": node["id"],
            "kind": node.get("kind"),
            "repository": node.get("repository"),
            "path": path,
            "topic_hub": node.get("topic_hub"),
            "path_exists_in_checkout": exists,
        }
        if node.get("kind") == "theorem-record" and exists:
            entry["record_status_line"] = status_line(ROOT / path)
        entry["provenance_class"] = (
            "VERIFIED-RECORD" if node.get("kind") == "theorem-record" and exists
            else "INDEX-ONLY" if exists
            else "EXTERNAL-OR-MISSING"
        )
        nodes.append(entry)
    payload = {
        "schema": "unified-theorem-node-provenance/v1",
        "source_registry": "docs/UNIFIED_THEOREM_EDGES.json",
        "node_count": len(nodes),
        "missing_paths": missing,
        "provenance_note": (
            "path_exists verifies the cited file is present in this "
            "checkout. record_status_line is the card's own Status field. "
            "Conversation-level provenance is not machine-derivable and is "
            "tracked in research/THEOREM_402_GRAPH_EXPANSION_STATUS.md."
        ),
        "nodes": nodes,
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {OUT} ({len(nodes)} nodes, {len(missing)} missing paths)")


if __name__ == "__main__":
    main()
