# 3D frame and shared-joint audit for the Vesica C6 panel cycle

**Date:** 3 December 2026  
**Status:** audit implementation added; numerical execution and CI acceptance pending.

## Purpose

The exact graph result in `VESICA_SIX_STATE_JITTERBUG_PANEL_CYCLE_2026-12-03.md` identifies six adjacent pairs in the eight-panel Jitterbug incidence graph. This note specifies the next geometric check using the actual Gray-continuation panel frames from `audits/jitterbug_panel_frames.py`.

## What is checked

For each of the six ordered panel pairs in the Vesica cycle, the audit:

1. resolves the actual shared cuboctahedron vertex from `panel_incidence()`;
2. verifies that exactly one point joint is shared;
3. reconstructs that joint independently from each panel's rigid-frame data, using the panel centroid, ordered-triangle frame and reference local vertex coordinate;
4. computes the relative frame rotation (U_{ab}(s)=R_a(s)^T R_b(s)), its SO(3) residuals and its variation along the sampled Gray path;
5. computes the ordered product of the six (U_{ab}) matrices around the cycle.

It also verifies that each of the two omitted antipodal panels retains three contacts with the selected six-cycle.

## Critical interpretation

The Jitterbug incidence used here is a **point-joint** incidence: two triangular panels share a cuboctahedron vertex, not a common edge. A shared point does not determine a unique hinge axis or a physical hinge transport. The audit therefore does not invent one.

The ordered product
[
`(R_1^T R_2)(R_2^T R_3) ... (R_6^T R_1) = I`
]
is a telescoping identity for the chosen panel frames. It is labelled `FRAME_GAUGE_TELESCOPING_IDENTITY_NOT_PHYSICAL_HOLONOMY`. It cannot be cited as evidence that the physical Cartan curvature or a connection holonomy vanishes.

The relative frame angles are numerical quantities tied to the documented ordered-triangle frame convention. Their variation along the Gray path is a kinematic diagnostic, not physical time evolution: the path parameter is pseudo-arclength.

## What this does not establish

- a hinge connection between panels;
- a Cartan or Ehresmann connection derived from the Jitterbug mechanism;
- a physical curvature or nontrivial holonomy;
- a Vesica phase selection of the omitted antipodal pair;
- a Q6/64-TG immersion or an equivalence with In2Infinity's Extended Jitterbug.

## Reproduction

```bash
python scripts/audit_vesica_jitterbug_frame_transport.py --ds 0.02
python -m unittest tests.test_vesica_jitterbug_frame_transport -v
```

The implementation is a reproducible numerical test harness. Its status must not be reported as a successful numerical result until these commands and the corresponding CI job have actually run.
