# Repository guide and maintenance contract

This file is the short operational map for the THEOREM repository. The README is the project overview; the generated theorem registers are the inventory; theorem cards are the canonical records.

## Sources of truth

| Need | Canonical location | Rule |
|---|---|---|
| Find a theorem and its status | `docs/THEOREM_MASTER_REGISTER.md` and `.csv` | One row per file path. Use `record_key`, not a reused display ID, as the unique key. |
| Read a theorem | `theorems/` | The card states hypotheses, derivation, evidence, limitations and open obligations. |
| Compare laws across strands | `docs/UNIFIED_LAWS_REGISTER.md` | Cross-links only; it does not replace theorem cards. |
| Reproduce a claim | `scripts/`, `audits/`, `tests/`, workflow files | Record the exact command, inputs, software assumptions and output. |
| Follow a research programme | `research/` and `docs/research/` | Research dossiers do not silently upgrade theorem status. |
| Preserve superseded work | `archive/` | Quarantine rather than delete; link the replacement. |

## Epistemic labels

- **PROVED / EXACT_CERTIFICATE:** a derivation or certificate with explicit assumptions and reproducible exact arithmetic.
- **NUMERICALLY_VERIFIED:** finite computations with stated tolerances, sample/refinement range and reproducible scripts.
- **CONDITIONAL:** follows only under listed hypotheses or a declared model.
- **CANDIDATE / OPEN:** conjectural, incomplete, or awaiting a decisive test.
- **EXPERIMENTALLY_VALIDATED:** use only with independent empirical validation; do not infer it from simulation.

A numerical residual is not an exact proof. Exact group-relation arithmetic and numerical covariance of an operator are separate claims and must be labelled separately.

## Main mathematical strands

- **Q6 / graph / Hodge / FEEC:** finite complexes, incidence, masses, Hodge operators, refinement and spectral audits.
- **RGS / Vesica / Jitterbug:** geometric reconstruction, hinge constraints, branch analysis and exact symbolic/interval certificates.
- **PSU–Anti-Twin / Cartan / spin:** two-sheet model specification, independent coframes and connections, interface conditions and Lorentzian lift obligations.
- **Gauge / Wilson / QLG:** lattice gauge actions, link and plaquette observables, discrete Dirac and spinor constructions.
- **Statistical geometry / barycentres:** weighted landmark ensembles, covariance response and the separate question of dynamical/transport interpretation.
- **Other source-specific projects:** remain in their own dossiers unless an explicit mathematical map justifies a cross-link.

Companion repositories hold application implementations and datasets; this repository holds theorem-level statements and their auditable mathematical support. Do not copy application outputs into theorem status without recording their provenance.

## Adding or updating a theorem

1. Create or update one canonical card under `theorems/`.
2. State assumptions before the claim; include a proof or a reproducible verification protocol.
3. Separate exact algebra, numerical evidence, model assumptions and physical interpretation.
4. Add or update a focused script and regression tests when computation is part of the evidence.
5. Link dependencies by exact file path; never resolve a duplicated display ID by guesswork.
6. Regenerate and validate the inventories:
   ```bash
   python3 scripts/build_theorem_register.py
   python3 scripts/check_theorem_register.py
   python3 -m pytest tests/
   ``
7. Update `docs/UNIFIED_LAWS_REGISTER.md` only after the canonical card and evidence have been reconciled.
8. Keep unrelated source material (for example, a separate visualization or medical-imaging presentation) out of Q6/PSU theorem records unless the user explicitly requests a documented cross-domain study.

## Merge gate

A PR is ready only when:
- its diff is limited to the declared scope;
- no workflow has duplicate YAML keys or duplicate step fields;
- the changed scripts import and run from a clean checkout;
- focused tests pass on the PR merge commit;
- theorem register generation and consistency checks pass when theorem inventory changes;
- claims in the card, register, README and audit output agree;
- any remaining failures or untested domains are stated explicitly.

Do not merge a PR merely because GitHub reports it mergeable. Mergeability is a branch-state property, not a scientific or CI approval.
