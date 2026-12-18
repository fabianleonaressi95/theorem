# Lean formalization: infinite concentric circles

This package formalizes a first geometric consequence of an ordered-field
coordinate model.

## Formal results

For every linearly ordered field K:

- the natural-number cast into K is injective;
- K is infinite;
- the radii r_n = n + 1 are positive;
- the origin-centered circles x² + y² = r_n² are nonempty;
- distinct indices give distinct circles;
- the family of these circles is infinite.

The final theorem specializes the result to the real plane.

## Foundational boundary

The index type ℕ is used as an existing Lean type. This development proves
that every linearly ordered field contains infinitely many distinct natural
number casts. It does **not** derive ℕ, the field structure, or the affine
plane from the point-existence axiom. That foundational construction remains
a separate stage and must not be conflated with this coordinate-model theorem.

## Build

From this directory:

```sh
lake update
lake exe cache get
lake env lean PointGeometry/InfiniteCircles.lean
```

Lean toolchain: `leanprover/lean4:v4.37.0`; Mathlib: `v4.37.0`.

## Epistemic status

The statements are intended as formal theorems under the stated assumptions.
Compilation status is pending the package CI run; no successful CI run is claimed
by this initial commit.
