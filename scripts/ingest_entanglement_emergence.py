#!/usr/bin/env python3
"""Normalize social-media literature leads without treating posts as scholarly evidence.

The importer preserves provenance, extracts unverified DOI/URL candidates, applies
transparent multi-label keyword tags, and leaves all scientific statuses UNASSESSED.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)
URL_RE = re.compile(r'https?://[^\s<>"\]]+', re.I)

FIELD_ALIASES = {
    "text": ("text", "message", "postText", "post_text", "content", "caption", "description"),
    "url": ("url", "postUrl", "post_url", "facebookUrl", "link", "permalink"),
    "date": ("time", "date", "createdAt", "created_at", "timestamp", "publishedAt"),
    "likes": ("likesCount", "likes", "reactionsCount", "reactionCount"),
    "comments": ("commentsCount", "comments", "commentCount"),
    "shares": ("sharesCount", "shares", "shareCount"),
    "author": ("author", "user/name", "userName", "profileName", "ownerName"),
    "group_url": ("facebookUrl", "inputUrl"),
    "title": ("title", "headline", "postTitle"),
}

THEMES = {
    "qca_discrete_dynamics": r"quantum cellular automata|\bqca\b|quantum walk|local automorph",
    "noninvertible_and_generalized_symmetry": r"non.?invertible|higher.?form|generalized symmetr|duality defect|categorical symmetr|non.?group",
    "qft_cft_and_conformal": r"quantum field theory|\bqft\b|\bcft\b|conformal field|operator product expansion|\bope\b|renormaliz",
    "gravity_holography_spacetime": r"quantum gravity|gravity|gravitational|spacetime|black hole|holograph|wormhole|\bads[0-9]?\b|\bds[0-9]?\b|de sitter",
    "condensed_matter_topology": r"condensed matter|fractional quantum hall|topological order|topological phase|anyon|spin liquid|superconduct|moir[eé]",
    "quantum_information_entanglement": r"entangl|quantum information|qubit|quantum error correction|tensor network|mutual information",
    "fermions_dirac_anomalies": r"weyl fermion|chiral fermion|dirac operator|fermion|anomal(y|ies)|overlap fermion",
    "many_body_statistical": r"many.?body|statistical mechanics|random matrix|thermalization|integrability|bethe ansatz",
    "mathematical_geometry_topology": r"discrete geometry|differential geometry|operator algebra|representation theory|lie group|lie algebra|simplicial|triangulat|lattice gauge",
    "susy_supertrace": r"supersymmetr|\bsusy\b|supertrace|superalgebra|supercharge",
}

CROSSWALK = {
    "qca_discrete_dynamics": ["Q6 graph/cubical complex; local operators; discrete evolution. New QCA axioms and locality proof required."],
    "noninvertible_and_generalized_symmetry": ["T120/T122 (Möbius/Pin transport, OPEN); T143 family (Anti-Twin, CONDITIONAL); define fusion/category data before identifying structures."],
    "qft_cft_and_conformal": ["QFT/gauge strand; T114 (gauge-covariant cubical Dirac–Kähler, PROVED); continuum/resolvent bridge remains a separate obligation."],
    "gravity_holography_spacetime": ["T136 (local Ricci reconstruction, CONDITIONAL); T157–T159 (curved FEEC/Whitney audits, NUMERICALLY_VERIFIED); Lorentzian limit and physical field equations remain open."],
    "condensed_matter_topology": ["Q6 spectral and representation records; distinguish graph/spectral invariants from physical topological phases and measured response."],
    "quantum_information_entanglement": ["Candidate connection to Q6 state space and operator algebras; requires explicit Hilbert-space, state, channel and entanglement definitions."],
    "fermions_dirac_anomalies": ["T114 and T115 (PROVED within their stated hypotheses); T118 (Wilson/path transport, NUMERICALLY_VERIFIED); chiral limit and anomaly cancellation require independent proofs."],
    "many_body_statistical": ["T131/T132 (Green–Kubo and OU, NUMERICALLY_VERIFIED); establish model assumptions before physical interpretation."],
    "mathematical_geometry_topology": ["T137 (weighted Hodge decomposition, PROVED); T149 and T157–T159 (FEEC audits, NUMERICALLY_VERIFIED); refinement/convergence claims must be checked individually."],
    "susy_supertrace": ["No SUSY or supertrace bridge is assumed. Require a graded space, supercharge, domain, algebra closure and regulated supertrace identity."],
}

def pick(row: dict[str, Any], aliases: tuple[str, ...]) -> Any:
    lower = {str(k).lower(): v for k, v in row.items()}
    for key in aliases:
        value = lower.get(key.lower())
        if value not in (None, ""):
            return value
    return ""

def as_int(value: Any) -> int:
    try:
        return int(float(str(value).replace(",", "")))
    except (TypeError, ValueError):
        return 0

def clean_doi_candidate(value: str) -> str:
    candidate = value.rstrip(".,;:")
    while candidate.endswith(")") and candidate.count(")") > candidate.count("("):
        candidate = candidate[:-1]
    return candidate

def normalize(row: dict[str, Any], row_number: int) -> dict[str, Any]:
    text = str(pick(row, FIELD_ALIASES["text"]) or "")
    title = str(pick(row, FIELD_ALIASES["title"]) or "")
    source_url = str(pick(row, FIELD_ALIASES["url"]) or "")
    group_url = str(pick(row, FIELD_ALIASES["group_url"]) or "")
    # Apify's Facebook Groups Scraper uses nested URL columns and user/name.
    url_values = [str(v) for k, v in row.items()
                  if v and ("url" in str(k).lower() or "link" in str(k).lower())]
    urls = list(dict.fromkeys(URL_RE.findall("\\n".join([text, *url_values]))))
    if source_url and source_url not in urls:
        urls.insert(0, source_url)
    searchable = "\\n".join([title, text, str(row.get("previewTitle") or ""),
                               str(row.get("previewDescription") or "")])
    doi_blob = "\\n".join([searchable, *url_values])
    dois = list(dict.fromkeys(clean_doi_candidate(m) for m in DOI_RE.findall(doi_blob)))
    themes = [name for name, pattern in THEMES.items() if re.search(pattern, searchable, re.I)]
    metrics = {k: as_int(pick(row, FIELD_ALIASES[k])) for k in ("likes", "comments", "shares")}
    return {
        "source_row": row_number,
        "source_platform": "Facebook",
        "source_url": source_url,
        "group_url": group_url,
        "date_raw": str(pick(row, FIELD_ALIASES["date"]) or ""),
        "author_raw": str(pick(row, FIELD_ALIASES["author"]) or ""),
        "title_raw": title,
        "text": text,
        "urls_found": urls,
        "doi_candidates_unverified": dois,
        "themes_keyword_screen": themes,
        "engagement": metrics,
        "engagement_total_proxy": sum(metrics.values()),
        "scholarly_reference_verified": False,
        "scientific_status": "UNASSESSED",
        "theorem_crosswalk_candidates": [item for theme in themes for item in CROSSWALK.get(theme, [])],
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("--outdir", type=Path, default=Path("literature/entanglement_emergence"))
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    records = []
    with args.input_csv.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for i, row in enumerate(reader, start=2):
            records.append(normalize(row, i))
    (args.outdir / "posts.normalized.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8"
    )
    counts = Counter(theme for r in records for theme in r["themes_keyword_screen"])
    summary = {
        "input_file": args.input_csv.name,
        "posts": len(records),
        "posts_with_text": sum(bool(r["text"].strip()) for r in records),
        "posts_with_doi_candidates": sum(bool(r["doi_candidates_unverified"]) for r in records),
        "theme_keyword_hits": dict(counts.most_common()),
        "method": "transparent multi-label keyword screen; categories overlap",
        "limitations": [
            "A social-media post is a discovery lead, not a scholarly source.",
            "DOI and URL strings are unverified candidates; resolve against publisher/Crossref records.",
            "Keyword tags are not a quality ranking or a literature review.",
            "All scientific statuses remain UNASSESSED until source-level review.",
            "Engagement is not scientific significance.",
        ],
    }
    (args.outdir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
