# T336 — Scope audit for the frozen T335 scalar

## Question

Can the T335 distance between its two frozen labelled hinge points be
promoted immediately to an invariant of the full 20-body mechanism by rigid
body geometry alone?

## Exact finite incidence test

T323 freezes 24 panel–DAP revolute incidences on 20 bodies. T336 resolves the
two T335 labels

- A = (panel (-1,-1,-1), DAP 3);
- B = (panel (1,-1,-1), DAP 5),

against those frozen incidences and compares the two endpoint body sets.

A distance between two points fixed in the same rigid body is preserved by
every motion of that body. Here the incidence body sets are

- A: its labelled panel and DAP 3;
- B: its labelled panel and DAP 5.

The sets are disjoint. Thus the T335 scalar is **not** one of the elementary
same-body distance invariants. The script also enumerates pairs of hinge
incidences which do share a rigid body and records their body-local point
distances, to make the criterion explicit.

Run:

```sh
python scripts/audits/t336_rigid_body_invariant_scope.py
```

## What this does and does not prove

- **EXACT_FINITE_INCIDENCE_CHECK:** the two fixed labels resolve uniquely,
  and their two incident-body sets have empty intersection.
- **LOGICAL LIMIT:** this only rules out the simplest promotion of the T335
  distance as a distance between two points carried by one common rigid body.
- **OPEN:** the remaining closed-loop constraints may still force this
  scalar, or another function of the poses, to be constant on the full
  constraint variety (F^{-1}(0)). Conversely, the scalar may vary there.
  T336 does not decide either possibility.
- **NEXT MATHEMATICAL TARGET:** derive a function on (SE(3)^{20}) and prove
  its constancy/separation on every solution of the complete fixed-local
  revolute equations, or certify a global continuation/component obstruction.

No Lean. No merge.
