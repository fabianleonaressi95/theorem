import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "ingest_entanglement_emergence.py"
spec = importlib.util.spec_from_file_location("ingest_entanglement_emergence", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_normalize_extracts_unverified_doi_and_keeps_status_unassessed():
    row = {
        "text": "A discussion of QCA and non-invertible symmetry. See https://doi.org/10.1234/Example.567",
        "url": "https://facebook.com/post/123",
        "likesCount": "12",
        "commentsCount": "3",
        "sharesCount": "2",
    }
    item = module.normalize(row, 2)
    assert item["source_row"] == 2
    assert "qca_discrete_dynamics" in item["themes_keyword_screen"]
    assert "noninvertible_and_generalized_symmetry" in item["themes_keyword_screen"]
    assert item["doi_candidates_unverified"]
    assert item["scholarly_reference_verified"] is False
    assert item["scientific_status"] == "UNASSESSED"
    assert item["engagement_total_proxy"] == 17

def test_missing_optional_fields_are_safe():
    item = module.normalize({"text": "No metrics or DOI here."}, 7)
    assert item["engagement_total_proxy"] == 0
    assert item["themes_keyword_screen"] == []
    assert item["scientific_status"] == "UNASSESSED"


def test_apify_facebook_groups_export_field_mapping():
    row = {
        "text": "A new paper on fractional quantum Hall edges.",
        "title": "Integrable Halperin edges",
        "url": "https://www.facebook.com/groups/example/permalink/123/",
        "facebookUrl": "https://www.facebook.com/share/g/example/",
        "user/name": "Example Author",
        "time": "2026-12-02T13:40:34.000Z",
        "likesCount": "7",
        "commentsCount": "2",
        "sharesCount": "1",
        "link": "https://doi.org/10.1234/example.567",
    }
    item = module.normalize(row, 2)
    assert item["author_raw"] == "Example Author"
    assert item["source_url"] == row["url"]
    assert item["group_url"] == row["facebookUrl"]
    assert item["title_raw"] == row["title"]
    assert "condensed_matter_topology" in item["themes_keyword_screen"]
    assert item["doi_candidates_unverified"] == ["10.1234/example.567"]
    assert item["scientific_status"] == "UNASSESSED"
