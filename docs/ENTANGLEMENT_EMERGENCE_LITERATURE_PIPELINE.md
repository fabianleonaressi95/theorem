# Entanglement & Emergence — literature discovery pipeline

**Status:** research specification / implementation entry point. This is not a completed systematic review.

## Purpose

Convert the Facebook-group export *Entanglement and emergence* into a traceable discovery corpus, then review the underlying scholarly sources and map only defensible mathematical connections into THEOREM.

The CSV is a social-media discovery source. Posts, reactions, comments and shares are not scholarly evidence and must never be treated as proof, validation, citation counts or measures of scientific importance.

## Pipeline

1. **Ingest:** preserve each raw row, original post text, post URL and raw date/author/title fields.
2. **Normalize:** emit JSONL records with source-row provenance and normalized engagement fields.
3. **Discover:** extract DOI and URL candidates; mark them *unverified*.
4. **Classify:** apply transparent multi-label keyword tags. A post may belong to several topics.
5. **Resolve sources:** manually verify DOI, title, authors, venue, year and publisher landing page. Record corrections without overwriting raw metadata.
6. **Review:** read the paper/abstract, capture its actual theorem/model/assumptions, methods, limitations and reproducibility artifacts.
7. **Crosswalk:** link to existing THEOREM cards only when a precise mathematical object, operator, map, hypothesis or proof obligation is shared.
8. **Audit:** tests and source links; preserve negative results and failed mappings.

## Initial topic taxonomy

- QCA and discrete quantum dynamics
- Non-invertible and generalized symmetries
- QFT/CFT and conformal methods
- Quantum gravity, holography and spacetime
- Condensed matter and topological phases
- Entanglement and quantum information
- Fermions, Dirac operators and anomalies
- Many-body and statistical physics
- Mathematical geometry and topology
- SUSY, superalgebras and supertraces

The executable keyword screen lives in `scripts/ingest_entanglement_emergence.py`. It intentionally labels every post `UNASSESSED`.

## THEOREM crosswalk — candidate links, not equivalences

| Topic | Existing repository anchors | What must be established |
|---|---|---|
| QCA | Q6 graph/cubical complex; local operator and discrete-dynamics work | A precise QCA definition, causal radius, unitarity/automorphism property and compatibility with Q6 incidence |
| Generalized/non-invertible symmetry | T120/T122 (OPEN); T143 family (CONDITIONAL) | Fusion rules/categories, defects, adjoints, composition and anomaly data; a two-sheet involution alone is insufficient |
| QFT/CFT | T114 (PROVED within stated hypotheses); gauge/QFT strand | A defined continuum limit, operator correspondence and control of resolvents/correlators |
| Gravity/holography | T136 (CONDITIONAL); T157–T159 (NUMERICALLY_VERIFIED audits) | Lorentzian reconstruction, field equations, convergence and physical observables |
| Condensed matter/topology | Q6 spectral and representation records | Distinguish graph invariants from a physical phase, bulk-boundary correspondence and robust observables |
| Entanglement/information | Q6 state-space/operator candidates | Specify Hilbert space, state, tensor factorization, channel and entanglement measure |
| Fermions/anomalies | T114/T115 (PROVED under stated hypotheses); T118 (NUMERICALLY_VERIFIED) | Chiral limit, index/anomaly calculation and continuum consistency |
| Many-body/statistical | T131/T132 (NUMERICALLY_VERIFIED OU/Green–Kubo audits) | State model assumptions and prove any claimed physical transport interpretation |
| FEEC/geometry | T137 (PROVED); T149/T157–T159 (NUMERICALLY_VERIFIED) | Distinguish finite-mesh identities from convergence and continuum geometry |
| SUSY/supertraces | No established bridge assumed | Construct a graded space and supercharge; prove algebra closure and define a regulated supertrace |

### Epistemic policy

Use the repository's existing statuses without promotion:

- `PROVED`: proof applies to the exact stated hypotheses.
- `EXACT_CERTIFICATE`: exact finite certificate, not automatically a continuum or physical theorem.
- `NUMERICALLY_VERIFIED`: reproducible computation, not proof.
- `CONDITIONAL`: conclusion depends on explicit additional assumptions.
- `CANDIDATE` / `HYPOTHESIS`: proposed structure.
- `OPEN`: unresolved.

Every literature item begins as `UNASSESSED`. Do not assign a THEOREM status to a paper or social post.

## Data products

Running the importer produces:

- `posts.normalized.jsonl`: one provenance-preserving record per input row;
- `summary.json`: counts and method limitations.

Example:

```bash
python3 scripts/ingest_entanglement_emergence.py path/to/dataset_facebook-groups-scraper.csv --outdir literature/entanglement_emergence
```

The raw CSV should remain outside version control unless licensing, privacy, platform terms and repository data policy have been reviewed. Prefer committing derived, minimized metadata and public scholarly references only.

## Acceptance criteria

- [ ] Importer handles Apify CSV exports with absent optional columns.
- [ ] Input row count equals output JSONL record count.
- [ ] Original post text and source URL are preserved in derived records.
- [ ] DOI candidates are explicitly unverified.
- [ ] Multi-label counts are reproducible and categories are documented as overlapping.
- [ ] No post receives a proof/validation status automatically.
- [ ] Each scholarly source has verified bibliographic metadata and a source-level review.
- [ ] Every crosswalk entry names the exact THEOREM record and explains the mathematical relation and its limits.
- [ ] New claims receive tests/audits and a separate theorem card only after the relevant proof or verification exists.

## Current limitations

The importer does not scrape Facebook, bypass platform limits, resolve DOI metadata online, infer paper titles from arbitrary prose, assess scientific quality, or prove mathematical equivalence. The raw supplied export is intentionally not committed to this repository. A first dataset-level screen and a human-review shortlist are documented in [ENTANGLEMENT_EMERGENCE_FIRST_SCREEN.md](ENTANGLEMENT_EMERGENCE_FIRST_SCREEN.md). The importer was subsequently adapted to the observed Apify schema (`user/name`, post permalink `url`, group URL `facebookUrl`/`inputUrl`, and nested URL-bearing fields). A regression test covers these fields. The repository test suite has not yet been executed in CI or a local checkout, and a complete review of all posts and their underlying papers remains future work.
