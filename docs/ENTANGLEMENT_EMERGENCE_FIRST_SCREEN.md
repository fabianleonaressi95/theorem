# Entanglement & Emergence — first dataset screen

**Status:** preliminary, reproducible discovery screen; not a systematic literature review.
**Input:** Apify Facebook Groups Scraper export, 2 December 2026.
**Raw export:** retained outside this repository. No post text, author names, profile identifiers, or engagement-by-post data are committed here.

## Dataset integrity

- Rows/posts: **705**.
- Rows with non-empty post text: **638** (67 have no text field).
- Date range: **2023-10-13 01:25:22 UTC — 2026-12-02 13:40:34 UTC**.
- Engagement totals in the export: 18,430 likes, 722 comments, 1,150 shares. These are descriptive platform counters only; they are not measures of scientific quality.
- The export has 1,012 columns, mostly nested attachment, link, and profile fields.
- 29 distinct DOI-shaped strings were found in 21 rows. They remain unverified candidates; malformed/trailing punctuation and duplicate mentions require normalization and publisher/Crossref resolution.
- 431 distinct arXiv URL candidates were found across URL-bearing fields in the raw export. This is a raw link inventory, not 431 unique papers: links may be duplicated, incidental, versioned, malformed, or quoted in unrelated posts.

## Multi-label topic screen

The screen uses the keyword expressions in `scripts/ingest_entanglement_emergence.py`, applied to post title, text, preview title, and preview description. A post may match multiple themes.

| Theme | Posts matched |
|---|---:|
| Condensed matter and topology | 254 |
| Quantum information and entanglement | 163 |
| Fermions, Dirac operators and anomalies | 138 |
| QFT/CFT and conformal methods | 93 |
| Gravity, holography and spacetime | 91 |
| Non-invertible and generalized symmetries | 87 |
| Many-body and statistical physics | 75 |
| Mathematical geometry and topology | 33 |
| QCA and discrete quantum dynamics | 10 |
| SUSY and supertraces | 2 |

These are **keyword hits**, not mutually exclusive clusters, topic prevalence estimates, or quality rankings. In particular, the low QCA/SUSY counts may reflect vocabulary and group posting behavior rather than research importance.

## Initial source shortlist for human review

The following are specific scholarly-source candidates found in the export and checked against their arXiv records. The checks establish title/abstract identity only; they do not constitute a full-paper review or a THEOREM result.

| Source candidate | Why it merits review | Possible THEOREM interface (not an equivalence) |
|---|---|---|
| [The SymTFT and Quantum Phases of Matter](https://arxiv.org/abs/2611.21715) | Review connecting ordinary/generalized symmetries, fusion-category symmetries, anomalies, and phases of matter. | Generalized-symmetry taxonomy; compare with T120/T122/T143 only after specifying defects, fusion data, and anomalies. |
| [Twist and Shout: defect lines on the Rényi torus](https://arxiv.org/abs/2611.25032) | Uses two-interval Rényi observables and topological defect lines to probe non-invertible symmetries and anomalies in 2D CFT. | Candidate bridge between entanglement observables and generalized symmetries; not a validation of the two-sheet/Anti-Twin construction. |
| [Higher-Group Statistics on Lattices](https://arxiv.org/abs/2611.16962) | Defines higher-group statistics through Berry phases of closed hopping-operator sequences and local moves. | Discrete defect transport / holonomy; compare only after defining the relevant chain complex, operators, and invariance. |
| [Non-Clifford quantum cellular automata from invertible topological quantum field theories](https://arxiv.org/abs/2607.21697) | Constructs microscopic QCAs from TQFT data, including higher-dimensional and non-Clifford examples. | Strong conceptual comparator for a Q6-local-dynamics program; Q6 is finite and does not inherit the paper's QCA axioms automatically. |
| [Spinal reflected entropy reveals logical magic](https://arxiv.org/abs/2611.31375) | Relates a reflected-entropy construction in the toric code to stabilizer Rényi entropy of a logical state. | Candidate for a carefully defined Q6 state-space / entanglement observable; requires Hilbert space, tensor factorization, state, and measure. |
| [On reflection positivity of lattice chiral fermions](https://arxiv.org/abs/2611.20084) | Studies reflection positivity and anomalous onsite symmetry for overlap Weyl fermions on Euclidean lattices. | Comparator for T114/T115/T118 and the chiral/continuum proof obligations; no direct theorem transfer. |
| [Discretising 2D Fermionic CFTs](https://arxiv.org/abs/2611.11807) | Addresses exact discretisation of non-chiral fermionic 2D CFTs and spin structures. | Candidate comparator for discrete Dirac/Kähler and spin-structure work; dimension and hypotheses differ from the Q6 target. |
| [Center anomalies without twists: torsion, exact degeneracies, and condensates](https://arxiv.org/abs/2611.21743) | Connects center anomalies, torsion, degeneracies, and condensates in a Hamiltonian setting. | Potential anomaly/torsion comparator; requires exact identification of cohomological and operator data. |

## Follow-up technical dossier

The eight shortlisted papers have been expanded into individual technical sheets, a comparison matrix, transfer limitations, and a staged work plan in [ENTANGLEMENT_EMERGENCE_EIGHT_PAPER_DOSSIER.md](ENTANGLEMENT_EMERGENCE_EIGHT_PAPER_DOSSIER.md). That dossier is explicitly record/abstract-level; full-PDF proof audits remain outstanding.

## Provisional THEOREM research priorities

1. **Generalized/non-invertible symmetry:** highest-value interface. Build a comparison table of symmetry type, defect codimension, fusion/composition, adjoints, anomaly, and observables. Keep T120/T122 OPEN and T143 CONDITIONAL unless the exact hypotheses are met.
2. **QCA and discrete dynamics:** specify a finite-cell Hilbert space, local algebra, causal neighborhood, and locality-preserving automorphism on Q6 (or a defined family of complexes). A graph update alone is not yet a QCA.
3. **Entanglement observables:** define the Hilbert space, state, subsystem factorization, reduced state, and entropy/magic functional before connecting the papers to Q6.
4. **Fermions and anomalies:** compare exact operator definitions and reflection/positivity hypotheses with T114/T115/T118; keep chiral and continuum claims separate.
5. **SUSY/supertrace:** only two posts match the current vocabulary screen. Treat this as a weak signal; do not infer a substantive SUSY literature strand from it.

## Importer correction after inspecting the real export

The actual Apify schema uses `user/name` for authors, `url` for the post permalink, `facebookUrl`/`inputUrl` for the group URL, and nested URL-bearing columns for links. The importer was updated to:
- map `user/name` and preserve post URL separately from group URL;
- scan URL-bearing columns and preview/title text for DOI/URL candidates;
- classify using title, text, preview title, and preview description;
- retain all imported posts as `UNASSESSED`.

A regression test for these Apify-specific fields was added. **The repository test suite has not yet been executed in a checkout/CI run**, so the code change is not labelled test-passing. The independent dataset screen above was computed from the attached CSV; it is not represented as an execution of the repository importer.

## Limitations and next gate

- Resolve each DOI/arXiv candidate against its canonical record and deduplicate versions and reposts.
- Separate papers/preprints from jobs, seminars, announcements, and general discussion.
- Read the primary papers, not just social summaries or abstracts.
- For each retained paper, record exact claim, assumptions, mathematical objects, proof method, limitations, and a stable source URL.
- Only then assign a THEOREM crosswalk, with statuses unchanged unless a separate proof/audit justifies a promotion.

**No raw Facebook export or personal profile data is included in this report.**
