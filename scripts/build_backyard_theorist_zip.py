#!/usr/bin/env python3
"""Build a curated ZIP submission for The Backyard Theorist.

Run from any directory:
    python scripts/build_backyard_theorist_zip.py

The archive contains only the reviewed Markdown dossier under
submissions/backyard-theorist/. It intentionally excludes the full repository.
"""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "submissions" / "backyard-theorist"
OUTPUT = ROOT / "dist" / "backyard-theorist-fabian-leo-naressi.zip"

REQUIRED = (
    "README.md",
    "01_research_overview.md",
    "02_results_and_epistemic_status.md",
    "03_collaboration_and_provenance.md",
    "04_references_and_repository_map.md",
)

def main() -> None:
    missing = [name for name in REQUIRED if not (SOURCE / name).is_file()]
    if missing:
        raise SystemExit(f"Missing dossier files: {', '.join(missing)}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name in REQUIRED:
            archive.write(SOURCE / name, arcname=f"backyard-theorist-submission/{name}")

    with ZipFile(OUTPUT) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise SystemExit(f"ZIP integrity check failed at: {bad_member}")
        if len(archive.namelist()) != len(REQUIRED):
            raise SystemExit("Unexpected ZIP member count")

    print(f"Created and verified: {OUTPUT}")
    print(f"Files: {len(REQUIRED)}")
    print(f"Bytes: {OUTPUT.stat().st_size}")

if __name__ == "__main__":
    main()
