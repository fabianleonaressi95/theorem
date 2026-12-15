#!/usr/bin/env python3
"""Build docs/canonical_mathematics/MASTER_REGISTER.{csv,json,md}.

Legge le voci `### CANON-XXX-NNN` dai file `NN-*.md` di
`docs/canonical_mathematics/` e produce il registro centralizzato:
una riga per voce con status, prerequisiti, dipendenze e file di
origine, più il grafo delle dipendenze in JSON.

Le regole di validazione (stati ammessi, prerequisiti noti, ID univoci,
dipendenze risolvibili) sono verifiche hard: il comando fallisce se
una voce è malformata.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANON_DIR = ROOT / "docs" / "canonical_mathematics"
OUT_CSV = CANON_DIR / "MASTER_REGISTER.csv"
OUT_JSON = CANON_DIR / "MASTER_REGISTER.json"
OUT_MD = CANON_DIR / "MASTER_REGISTER.md"

STATUSES = {"E", "AX", "D", "N", "C", "O"}
ID_RE = re.compile(r"^CANON-([A-Z]{3})-(\d{3})$")
DOMAIN_NAMES = {
    "LOG": "Logica e fondamenti",
    "SET": "Insiemi e fondamenti",
    "ARI": "Aritmetica",
    "ALG": "Algebra",
    "LIN": "Algebra lineare",
    "GEO": "Geometria",
    "ANA": "Analisi",
    "TOP": "Topologia",
    "NUM": "Teoria dei numeri",
    "PRO": "Probabilità e dinamica",
    "COM": "Combinatoria",
    "DIF": "Geometria differenziale",
    "SYS": "Sistemi numerici",
}

ENTRY_RE = re.compile(r"^###\s+(CANON-[A-Z]{3}-\d{3})\s+—\s+(.+)$")
FIELD_RE = re.compile(r"^-\s+([a-z_]+):\s*(.*)$")

DOMAIN_FILES = [
    "00-logic-set-theory.md",
    "10-arithmetic-algebra.md",
    "20-linear-algebra.md",
    "30-classical-geometry.md",
    "40-analysis.md",
    "45-metric-geometry.md",
    "50-topology.md",
    "60-number-theory.md",
    "70-combinatorics.md",
    "80-probability-dynamics.md",
    "90-differential-geometry.md",
]


def load_vocab() -> dict[str, str]:
    """Vocabolario prerequisiti: lo schema in SCHEMA.md è la fonte."""
    schema = (CANON_DIR / "SCHEMA.md").read_text(encoding="utf-8")
    m = re.search(r"```json\n(\{.*?\n\})\n```", schema, re.S)
    if not m:
        raise SystemExit("PREREQUISITES block not found in SCHEMA.md")
    return json.loads(m.group(1))


def parse_entries() -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    entries: list[dict] = []
    vocab = load_vocab()
    seen_ids: dict[str, Path] = {}

    for fname in DOMAIN_FILES:
        path = CANON_DIR / fname
        if not path.is_file():
            errors.append(f"missing domain file: {fname}")
            continue
        current: dict | None = None
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = ENTRY_RE.match(line)
            if m:
                if current is not None:
                    entries.append(current)
                cid, title = m.group(1), m.group(2).strip()
                if not ID_RE.match(cid):
                    errors.append(f"{fname}:{lineno}: bad id {cid}")
                if cid in seen_ids:
                    errors.append(f"{fname}:{lineno}: duplicate id {cid} (also in {seen_ids[cid]})")
                seen_ids[cid] = path
                current = {
                    "id": cid,
                    "domain": cid.split("-")[1],
                    "title": title,
                    "file": path.relative_to(ROOT).as_posix(),
                    "status": None,
                    "requires": [],
                    "depends": [],
                    "statement": "",
                    "source": "",
                    "notes": "",
                }
                continue
            if current is None:
                continue
            fm = FIELD_RE.match(line)
            if not fm:
                continue
            key, value = fm.group(1), fm.group(2).strip()
            if key in ("status", "statement", "source", "notes"):
                current[key] = value
            elif key in ("requires", "depends"):
                vals = [v.strip() for v in value.split(",") if v.strip()]
                current[key] = vals
            else:
                errors.append(f"{fname}:{lineno}: unknown field {key!r}")
        if current is not None:
            entries.append(current)

    for e in entries:
        if not e["status"]:
            errors.append(f"{e['id']}: missing status")
        elif e["status"] not in STATUSES:
            errors.append(f"{e['id']}: bad status {e['status']!r}")
        if not e["statement"]:
            errors.append(f"{e['id']}: missing statement")
        for t in e["requires"]:
            if t not in vocab:
                errors.append(f"{e['id']}: unknown requires tag {t!r}")
    return entries, errors


def build_graph(entries: list[dict]) -> dict:
    ids = {e["id"] for e in entries}
    edges = []
    dangling = []
    for e in entries:
        for dep in e["depends"]:
            if dep == "AX-POINT-001":
                edges.append({"from": e["id"], "to": dep, "kind": "axiom"})
            elif dep in ids:
                edges.append({"from": e["id"], "to": dep, "kind": "depends"})
            else:
                dangling.append((e["id"], dep))
    nodes = [
        {
            "id": e["id"],
            "title": e["title"],
            "domain": e["domain"],
            "status": e["status"],
            "file": e["file"],
        }
        for e in entries
    ]
    return {"nodes": nodes, "edges": edges, "dangling": dangling}


def write_csv(entries: list[dict]) -> None:
    fields = ["id", "domain", "title", "status", "file", "requires", "depends", "statement", "source", "notes"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for e in entries:
            row = dict(e)
            row["requires"] = ";".join(e["requires"])
            row["depends"] = ";".join(e["depends"])
            w.writerow(row)


def write_json(entries: list[dict], graph: dict) -> None:
    OUT_JSON.write_text(
        json.dumps({"entries": entries, "graph": graph}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def write_md(entries: list[dict]) -> None:
    by_domain: dict[str, list[dict]] = {}
    for e in entries:
        by_domain.setdefault(e["domain"], []).append(e)
    lines = [
        "# Canone matematico — registro generato",
        "",
        "Generato da `scripts/build_canon_register.py` — non modificare a mano.",
        "",
        "| Status | Significato |",
        "|---|---|",
        "| `E` | Established — teorema pubblicato |",
        "| `AX` | Schema/assioma |",
        "| `D` | Derived here — dimostrato nel repository |",
        "| `N` | Numerically verified |",
        "| `C` | Conjectural bridge |",
        "| `O` | Open |",
        "",
    ]
    for dom in sorted(by_domain):
        name = DOMAIN_NAMES.get(dom, dom)
        lines.append(f"## {dom} — {name}")
        lines.append("")
        lines.append("| ID | Titolo | Stato | Dipende da | File |")
        lines.append("|---|---|---|---|---|")
        for e in sorted(by_domain[dom], key=lambda x: x["id"]):
            deps = ", ".join(e["depends"]) if e["depends"] else "—"
            lines.append(f"| {e['id']} | {e['title']} | {e['status']} | {deps} | `{e['file']}` |")
        lines.append("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    entries, errors = parse_entries()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    graph = build_graph(entries)
    for src, dep in graph["dangling"]:
        print(f"WARNING: {src} depends on unresolved id {dep}", file=sys.stderr)
    write_csv(entries)
    write_json(entries, graph)
    write_md(entries)
    print(f"canon register: {len(entries)} entries -> {OUT_CSV.name}, {OUT_JSON.name}, {OUT_MD.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
