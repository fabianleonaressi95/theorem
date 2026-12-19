# Incidence geometry — Lean formalization

This directory contains a Lean 4 formalization of a finite incidence structure, two semantic non-entailment certificates, and an involutive duality operation.

## Contents

- `IncidenceGeometry.lean` — complete source file, including:
  - abstract incidence-axiom statements;
  - a seven-object finite incidence model;
  - a certificate that the model satisfies axioms 001–003 and refutes 004;
  - the dual finite model, which satisfies 001, 003, 004 and refutes 002;
  - a generic proof that dualization applied twice is the identity;
  - a combined dependency-audit theorem.

## Verification environment and status

The author reported successful interactive compilation of the successive Lean blocks in a Mathlib-enabled environment using Lean toolchain `leanprover/lean4:v4.37.0`.

**Repository verification status: not yet independently CI-verified.** This repository does not currently provide a root-level Lean/Lake project configuration for this directory. The source imports `Mathlib`; run it from a Mathlib-enabled Lake project with the matching Lean toolchain:

```bash
lake env lean formalization/incidence/IncidenceGeometry.lean
```

A reproducible project manifest and automated CI job should be added only after pinning a Mathlib revision compatible with the selected Lean toolchain.

## Mathematical scope and caveats

The finite model has objects `Fin 7`:

- points: 0, 1, 2;
- lines: 3, 4, 5, 6;
- incidences: (0,3), (1,3), (1,4), (2,4), (0,5), (2,5).

Line 6 is empty. This gives a concrete countermodel to axiom 004 while axioms 001–003 hold.

The dual structure exchanges the point and line predicates and reverses incidence. In that dual model, axiom 002 fails while 001, 003, and 004 hold.

These are **semantic countermodel certificates** for the explicitly defined class of incidence structures. They establish non-entailment in that class. They do not, by themselves, establish syntactic independence in an arbitrary larger axiom system, nor do they prove that the separately declared abstract axiom constants hold in every interpretation.

The formalization deliberately distinguishes:
- theorem-level proofs in Lean;
- the concrete finite interpretation used as a countermodel;
- claims that would require additional axioms or a broader metatheoretic argument.

No `sorry` is intended in the source.
