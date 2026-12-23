# T325 — M_T endpoint incidence and DAP-pairing audit

**Epistemic status: EXACT_COMBINATORIAL.** This task resolves the labelled incidence ambiguity at the tetrahedral-branch endpoint before attempting an endpoint Jacobian.

## Exact endpoint structure

At \(\lambda=1/2\), the complementary edge fractions \(\lambda\) and \(1-\lambda\) coincide. The eight labelled panels therefore have 24 panel-vertex incidences supported on the six tetrahedron-edge midpoints. Each midpoint has multiplicity four: two adjacent tetrahedron faces, each carrying both duplicate panel labels.

At each midpoint, the two panels on one face can be bijectively paired with the two panels on the other face in exactly two ways:

- the continuation pairing selected by the interior \(M_T\) branch (complementary branch labels);
- the alternative pairing (equal branch labels).

The six local choices are independent at the incidence level, giving \(2^6=64\) global endpoint pairing assignments.

## Why this matters

The endpoint coincidence does not itself determine which revolute incidences survive. A Jacobian formed by arbitrarily pairing the four incidences would silently choose one endpoint mechanism. T325 therefore records the interior continuation matching separately from the alternative matching. The next task must construct the labelled endpoint Jacobians for these assignments and test their ranks and nonlinear compatibility.

## Scope

This is an exact combinatorial incidence certificate. It does **not** prove an exact endpoint Jacobian rank, integrability of the two collapsing infinitesimal modes, or a finite path from \(M_T\) to \(M_O\).
