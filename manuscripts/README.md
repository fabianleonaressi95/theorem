# Manuscripts and research notes

This directory contains cleaned mathematical notes, critical audits, and records of external manuscripts. It is **not** a list of peer-reviewed publications. A document is not promoted to a scientific result merely because it uses physical terminology, displays equations, or reports numerical output.

## Integrated research synthesis

- [Q6 discrete calculus and established laws](Q6_DISCRETE_CALCULUS_AND_ESTABLISHED_LAWS.md) — version 0.7 partial proof-bearing synthesis with appendices A–I; not yet the complete theorem paper.
- [Live theorem coverage ledger](Q6_THEOREM_COVERAGE_LEDGER.md) — 311-file snapshot, 284 registered paths, 27 unregistered live records, and article-level proof/disposition tracking.
- [Cross-repository theorem and law coverage ledger](Q6_CROSS_REPOSITORY_COVERAGE_LEDGER.md) — 311 primary theorem files, 51 companion formal records, 14 overlapping catalogue summaries, exact source snapshots and article dispositions.
- [Complete theorem-and-law proof coverage plan](Q6_FULL_THEOREM_PROOF_COVERAGE_PLAN.md) — mandatory two-repository inventory, 27-chapter theorem map, companion S01–S51 reconciliation, 14-entry catalogue, proof format, dependency-closure rules and publication release gate.
- [RGS–PSU–PRISM–Q6–QLG: 27-chapter integrated monograph](../monographs/RGS_PSU_PRISM_Q6_QLG_MONOGRAPH_27_CHAPTERS.md) — principal synthesis with definitions, theorem interfaces, source provenance, numerical boundaries and open derivations.
- [Canonical synthesis and closure programme](SINTESI_CANONICA_RGS_PSU_PRISM_Q6_QLG.md) — concise architectural overview.

## Active, cleaned research notes

These are the parts that can be stated precisely without importing unsupported physical conclusions:

| Document | Scope | Status |
|---|---|---|
| [A geometrically decaying inhomogeneous spin chain](INHOMOGENEOUS_SPIN_CHAIN.md) | Exact coupling profile, finite-chain Hamiltonian, summability and elementary operator bound | Mathematical model definition; numerical claims not certified |
| [Scalar–torsion variational identity](SCALAR_TORSION_VARIATIONAL_IDENTITY.md) | Scalar variation of one explicitly displayed scalar–torsion action | Conditional derivation; not a complete tetrad/spin-connection solution |

These notes are deliberately narrower than the source documents. They preserve useful equations and remove conclusions that do not follow from them.

- [Technical audit of T047–T049D](T047_T049D_TECHNICAL_AUDIT.md) — EC spin scaling, varying-space calibration, microscopic correlators, and the corrected Lorentz boost convention.
- [Mosco convergence for curved cubical refinements](MOSCO_CURVED_CUBICAL_REFINEMENT_OPEN_PROBLEM.md) — standalone open-problem dossier, five-factor PRISM refinement baseline, non-affine cell-map hypotheses, Mosco proof obligations, compactness and review questions.
- [XCont emergent-dynamics integration](XCONT_EMERGENT_DYNAMICS_INTEGRATION.md) — research mapping of evolutionary cellular automata, initial-state co-evolution, symbolic billiards and graph convolution to PRISM/Q6, with attribution, exact model definitions and implementation work packages.
- [X6 symbolic billiard coding](X6_SYMBOLIC_BILLIARD_CODING.md) — circle-rotation coding, exact rational convergents, finite-word observables and Q6 six-bit block labels.
  - Implemented: [PRISM CA engine](../models/prism_cellular_automata.py), [rule/initial-state genetic search](../models/prism_ca_evolution.py), [CLI](../scripts/run_prism_ca_evolution.py), [CA tests](../tests/test_prism_cellular_automata.py), [multi-seed benchmark](../scripts/run_prism_ca_benchmark.py), [two-population co-evolution CLI](../scripts/run_prism_ca_coevolution.py), and [evolution tests](../tests/test_prism_ca_evolution.py). The [dedicated GitHub Actions workflow](../.github/workflows/prism-ca.yml) runs this regression subset.
  - X6 symbolic coding: [model](../models/prism_billiard_coding.py), [runner](../scripts/run_prism_billiard_coding.py), [tests](../tests/test_prism_billiard_coding.py).
  - Five-dimensional flat calibration: [generator](../scripts/rgs_prism_product_refinement.py) and [M0–M4 tests](../tests/test_t048_rgs_prism_product_refinement.py); this does not prove the curved Mosco limit.

## Theorem extraction from audited sources

The defensible identities have been promoted to standalone theorem records in the repository's [theorem register](../README.md#theorem-and-result-register):

- [T050 — Geometric spin-chain summability and operator bound](../theorems/T050-geometric-spin-chain-bounds.md)
- [T051 — Crank–Nicolson unitarity for a fixed Hermitian Hamiltonian](../theorems/T051-crank-nicolson-unitarity.md)
- [T052 — Scalar Euler–Lagrange equation for the displayed scalar–torsion action](../theorems/T052-scalar-torsion-variation.md)
- [T053 — Conditional exterior-square projector lemma](../theorems/T053-exterior-square-projector-lemma.md)
- [Exact T053 source-matrix audit](../audits/audit_t053_exterior_square.py) — exact check for the one icosahedral (C_6/C_{15}) construction, not a group-equivariance or irreducibility proof.
- [T054 — Static radial Klein–Gordon reduction](../theorems/T054-static-radial-klein-gordon.md)

Each record states its hypotheses, proof and non-conclusions. T053 remains a conditional abstract lemma. The source PDF provides construction code and a rounded eigenspectrum; the exact symmetry and square-identity checks for its specific icosahedral matrix are reproduced separately in the repository audit script, not attributed to the PDF. Group equivariance and irreducibility remain unverified.

## Critical audits and source provenance

| Source | Editorial status | Use |
|---|---|---|
| [FORMULAZIONE — critical audit](FORMULAZIONE_CRITICAL_AUDIT.md) | Historical exploratory compilation; not a validated paper or solution report | Identifies variational, teleparallel, gauge, LQG and phenomenological claims that cannot be retained as results |
| [Naressi Law — critical audit](naressi-law/README.md) | Internal working manuscript; not peer-reviewed; physical extensions unsupported | Use together with the cleaned spin-chain note; do not cite its former UV/RG/Yang–Mills conclusions |
| [NVM external manuscript — editorial assessment](NVM_EXTERNAL_MANUSCRIPT_ASSESSMENT.md) | External candidate-model manuscript by Michael Blasco (October 2026); publication status unverified | Comparative reading only; not evidence for RGS–PSU |
| [Consolidated audit of four exploratory PDFs](FOUR_PDF_CONSOLIDATED_AUDIT.md) | Critical review of dirac.pdf, siiiiiii.pdf, soluzione.pdf and yess.pdf | Records defensible residue, failed claims and next mathematical requirements; not a paper |

## Source files and archival policy

Original PDFs and imported documents are not automatically scientific papers. They belong in the source inventory or archive, not in the active research-note list. The repository's [source-file inventory](../library-inventory/README.md) records Library provenance; [quarantined files](../archive/README.md) records files whose identity or relevance is unresolved.

No source is deleted merely because its claims are rejected. A source may be removed from the active bibliography, quarantined, or deleted only when its identity, duplication or irrelevance has been established. The original Library upload is not modified by changes in this repository.

## Publication-status categories

- **Published / peer-reviewed:** publication venue and bibliographic record independently identifiable.
- **Preprint:** publicly deposited manuscript without a verified peer-review outcome.
- **Internal research note:** working document produced within the programme; not an independent source.
- **Technical report / computational audit:** reproducibility or implementation document, not automatically a mathematical proof.
- **Unverified external manuscript:** bibliographic status, provenance, or claims still require checking.
- **Non-standard / speculative source:** retained for critical analysis; not used as scientific evidence for the programme's theorems.

## Editorial acceptance checklist

Before a manuscript is promoted as a scientific result, it must provide:

1. A precise problem statement, definitions, conventions and units.
2. Explicit hypotheses and a derivation for every theorem or claimed physical relation.
3. Correct use of established mathematical and physical terminology.
4. Traceable primary references for standard results.
5. Reproducible computations, source code, raw data, tolerances and convergence checks.
6. Limiting cases, dimensional analysis, counterexamples and appropriate null models.
7. A clear separation between theorem, conditional result, numerical observation, candidate model, conjecture and speculation.
8. A statement of what the work does **not** establish.

Claims about quantum gravity, Yang–Mills mass gaps, particle spectra, cosmology, energy extraction, or new fundamental interactions require their own complete mathematical and/or empirical justification. They must not be inferred from numerical coincidences, geometric analogies, fitted constants, or terminology alone.

## Citation rule

An internal manuscript may document the origin of an idea, but it cannot serve as independent evidence for that same idea. A non-standard source may be quoted to reconstruct its proposal, but its statements must be checked against primary literature, established theory, and explicit mathematical or experimental tests.

The theorem records and verification matrix—not this catalogue—control the status of mathematical claims.
