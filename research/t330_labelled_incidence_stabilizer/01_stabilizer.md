# T330 — Stabilizer of the labelled Stachel incidence package

## Definition

The panel–DAP incidence graph is the cube graph Q3: eight panel vertices,
twelve DAP edges, panel degree three and DAP degree two. Its full graph
automorphism group has order 48.

T330 computes the subgroup preserving the body-wise scalar data:

- at each panel: the 3x3 projective axis Gram matrix and the 3x3 matrix
  of distances among its three hinge points;
- at each DAP: the 2x2 projective Gram matrix of its two axes and the
  separation of its paired hinge points.

These quantities are invariant under independent rigid changes of the
local frame of each body. A graph automorphism acts on panel labels and
induces the corresponding permutation of DAP edges; it belongs to the
stabilizer exactly when all local blocks are preserved.

## Comparison

The audit computes the stabilizer separately for the frozen M_O package
and for the M_T package at r=1/4 after the T324 incidence relabelling.
It also computes their common subgroup and its panel/DAP orbits.

## Interpretation boundary

If the two stabilizers coincide, this scalar package does not distinguish
the sampled representatives. If they differ, the stabilizer orders and
orbits identify the combinatorial symmetry breaking. Neither outcome alone
proves that M_O and M_T are or are not in the same connected component of
the nonlinear SE(3)^20 configuration variety.

**Epistemic status:** EXACT_ENUMERATION_OF_AUT_Q3; NUMERIC_STABILIZER_OF
BODYWISE_INVARIANT_PACKAGE; GLOBAL_COMPONENT_CONNECTIVITY_OPEN.

Run:

    python scripts/audits/t330_labelled_incidence_stabilizer.py
