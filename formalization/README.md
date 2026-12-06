# Lean 4 / Mathlib formalization programme

This directory is the formalization layer for the THEOREM research corpus.

## Scope and epistemic policy

A result being absent from Mathlib is not an obstacle: new definitions and propositions can be introduced in this repository. Mathlib supplies reusable foundations; Lean's kernel checks the proof terms.

The Markdown theorem cards remain the canonical research records. Lean files formalize selected statements and must link back to exact card paths. A formalization is not allowed to strengthen a card silently or erase its assumptions.

Use these labels in the register:

- **definition** — an object has been encoded in Lean; no theorem is thereby established.
- **proved** — a theorem has a completed proof accepted by Lean's kernel.
- **conditional** — the formal statement explicitly includes the hypotheses on which it depends.
- **conjecture** — statement encoded, proof absent.
- **numerical-only** — computational evidence exists but no Lean proof is claimed.
- **open** — statement or required bridge is not yet sufficiently specified.

Never use `sorry`, `admit`, or new axioms to mark a result as proved. If an axiom is mathematically necessary for a model, state and document it explicitly and do not call the result unconditional.

## Initial modules

- `RGS/Basic.lean`: a small original RGS polynomial definition and elementary kernel-checkable properties. This is a pipeline smoke test, not a claim that the polynomial has a physical interpretation.
- Future modules should be added only after extracting exact definitions and hypotheses from their source theorem cards.

## Prioritized formalization queue

1. **Finite exact algebra** — integer/rational identities and finite-dimensional linear algebra with fully specified matrices.
2. **Q6 combinatorics and cubical cochains** — finite vertex/edge/face types, incidence maps, chain identities, ranks and spectra. Numerical spectra must be replaced by exact constructions before claiming proofs.
3. **Gamma and normalized integration** — define the dimensionless integration coordinate explicitly, then formalize substitutions and integral identities with their domains and convergence hypotheses.
4. **Pellis integral results** — formalize only after the integrands, branches, contours/domains, and exact coefficient conventions are fixed.
5. **Jitterbug and polyhedral geometry** — incidence and metric statements first; distinguish static metric obstructions from moving mechanisms.
6. **RGS/PRISM/QLG bridges** — encode maps and commuting diagrams explicitly. Physical interpretations remain conditional on separately stated model assumptions.

## Build status

This first commit deliberately does not pin a Lean toolchain or Mathlib revision. The repository snapshot inspected for this work did not expose an existing Lean project or `lean-toolchain`; choosing a version without checking the project's CI/runtime would create an unverified build configuration. The source module is therefore a formalization seed, not yet a CI-certified Lean package.

Next setup gate: select a Lean release supported by the available environment, pin the matching Mathlib revision, run `lake build`, and add a dedicated GitHub Actions workflow. Until that gate passes, do not label this module as compiled or verified.
