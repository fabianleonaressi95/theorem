"""Tests for explicit dependency extraction (not arbitrary prose mentions)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_explicit_dependencies import (  # noqa: E402
    _expand_tokens, _range_tokens, _linked_targets, _resolve_token,
    audit_repository, declared_blocks,
)


def test_dependency_parser_ignores_body_mentions():
    text = """# T999 — Example

**Status:** open.
**Dependencies:** T001, T002 (base results).

The discussion later mentions T003 and T004, but those are not declared
dependencies and must not enter the register.
"""
    assert declared_blocks(text) == ["T001, T002 (base results)."]


def test_dependency_ranges_expand_inclusive():
    assert _expand_tokens("T068–T070; T093-T095") == [
        "T068", "T069", "T070", "T093", "T094", "T095"
    ]


def test_range_membership_is_explicit_and_inclusive():
    assert _range_tokens("T091–T107") == {
        f"T{n:03d}" for n in range(91, 108)
    }


def test_suffixed_dependency_tokens_are_preserved():
    assert _expand_tokens("T113-A, T113-D, T113-G") == [
        "T113-A", "T113-D", "T113-G"
    ]


def test_markdown_theorem_link_resolves_to_exact_path():
    source = ROOT / "theorems/T021-rumin-analytic-torsion-2I.md"
    targets, remainder = _linked_targets(
        "[T010 — Rumin spectral reduction](T010-rumin-spectrum-poincare-sphere.md)",
        source,
    )
    assert targets == ["theorems/T010-rumin-spectrum-poincare-sphere.md"]
    assert "T010" not in remainder


def test_unique_and_ambiguous_resolution_are_distinguished():
    ids = {
        "T010": [
            "theorems/T010-para-kahler-liouville-psu.md",
            "theorems/T010-rumin-spectrum-poincare-sphere.md",
        ],
        "T063": ["theorems/T063-spin3-double-cover.md"],
    }
    keys = {
        "T113A-metric-action-phonon-phason-mode-sensitivity":
            "theorems/T113A-metric-action-phonon-phason-mode-sensitivity.md",
        "T113G-cut-project-symmetry-rank-two-isotropy":
            "theorems/T113G-cut-project-symmetry-rank-two-isotropy.md",
    }
    assert _resolve_token("T010", ids, keys)["status"] == "ambiguous"
    assert _resolve_token("T063", ids, keys)["target_path"] == ids["T063"][0]
    resolved = _resolve_token("T113-G", ids, keys)
    assert resolved["target_record_key"] == "T113G-cut-project-symmetry-rank-two-isotropy"
    assert resolved["target_path"] == keys["T113G-cut-project-symmetry-rank-two-isotropy"]
    keys = [
        "T113A-metric-action-phonon-phason-mode-sensitivity",
        "T113G-cut-project-symmetry-rank-two-isotropy",
    ]
    assert _resolve_token("T010", ids, keys)["status"] == "ambiguous"
    assert _resolve_token("T063", ids, keys)["target_path"] == ids["T063"][0]
    resolved = _resolve_token("T113-G", ids, keys)
    assert resolved["target_path"] == keys["T113G-cut-project-symmetry-rank-two-isotropy"]
    assert _resolve_token("T113G", ids, keys)["target_path"] == keys[
        "T113G-cut-project-symmetry-rank-two-isotropy"
    ]


def test_repository_audit_uses_only_declared_dependency_metadata():
    audit = audit_repository()
    assert audit["cards_scanned"] == len(list((ROOT / "theorems").rglob("*.md")))
    records = audit["records"]
    assert any(
        r["source_path"] == "theorems/T021-rumin-analytic-torsion-2I.md"
        and r.get("target_path") == "theorems/T010-rumin-spectrum-poincare-sphere.md"
        for r in records
    )

    # The historical T095 adapter was implemented in T094 and its
    # prescribed two-core fixture. All three former T095 declarations now
    # resolve to the actual T094 source rather than an invented card.
    assert audit["ambiguous_references"] == 0
    assert audit["unresolved_references"] == 0
    assert not any(r.get("token") == "T095" for r in records)
    for source in (
        "theorems/T096-airy-strain-holonomy-nonidentifiability.md",
        "theorems/T097-barycentric-kinematic-frank-burgers-law.md",
    ):
        assert any(
            r["source_path"] == source
            and r.get("target_path") == "theorems/T094-se2-holonomy-morandotti-audit.md"
            for r in records
        )

    # A numeric range includes every card with a display ID inside that
    # range. Duplicate T099 records are all members of S011's T091–T107 range.
    assert any(
        r["source_path"] == "theorems/T097-barycentric-kinematic-frank-burgers-law.md"
        and r.get("token") == "T095" and r["status"] == "unresolved"
        for r in records
    )
    s011_t099 = [
        r for r in records
        if r["source_path"] == "theorems/S011-fdt-density-cone-riemann-cartan-kathara-maxwell.md"
        and r.get("token") == "T099"
    ]
    assert len(s011_t099) == 3
    assert all(r["status"] == "resolved" and r.get("range_expansion") for r in s011_t099)
    assert not any(
        r["source_path"] == "theorems/FACTOR_HALF_ORIGINS_LIOUVILLE_LITERATURE_2026-11-24.md"
        for r in records
    )

def test_generator_dependency_index_uses_exact_paths():
    from build_theorem_register import explicit_dependency_index

    index = explicit_dependency_index()
    assert (
        "theorems/T010-rumin-spectrum-poincare-sphere.md"
        in index["theorems/T021-rumin-analytic-torsion-2I.md"]
    )
    assert (
        "theorems/T016-nielsen-ninomiya.md"
        in index["theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md"]
    )
    assert (
        "theorems/T016-nielsen-ninomiya-q6-audit.md"
        in index["theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md"]
    )
    assert not any(
        dependency.startswith("T")
        for dependencies in index.values()
        for dependency in dependencies
    )
    assert (
        "theorems/T094-se2-holonomy-morandotti-audit.md"
        in index["theorems/T097-barycentric-kinematic-frank-burgers-law.md"]
    )
    assert not any(
        dependency.startswith("unresolved:")
        for dependencies in index.values()
        for dependency in dependencies
    )

def test_generator_dependency_index_uses_exact_paths():
    from build_theorem_register import explicit_dependency_index
    index = explicit_dependency_index()
    assert "theorems/T010-rumin-spectrum-poincare-sphere.md" in index[
        "theorems/T021-rumin-analytic-torsion-2I.md"
    ]
    assert "theorems/T016-nielsen-ninomiya.md" in index[
        "theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md"
    ]
    assert "theorems/T016-nielsen-ninomiya-q6-audit.md" in index[
        "theorems/T147-spinorial-rgs-q6-spin6-dirac-antitwin.md"
    ]
    assert not any(
        dependency.startswith("T")
        for dependencies in index.values() for dependency in dependencies
    )
    assert "unresolved:T095" in index[
        "theorems/T097-barycentric-kinematic-frank-burgers-law.md"
    ]
