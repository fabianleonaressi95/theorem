# Issue #398 — Eight-panel incidence and frame checkpoint

**Status:** `PASS_EXACT_INCIDENCE_NUMERIC_FRAMES_PHASE_TRANSPORT_OPEN`.

This checkpoint makes the eight-panel geometry explicit without claiming that the planar six-sector Vesica phase is already identified with the eight three-dimensional panels.

## Construction

The source is `scripts/audit_vesica_jitterbug_stachel_reconstruction.py::reconstruct(t)`, the existing Stachel HEUREKA (M_O) reconstruction. The eight panels are indexed by sign triples
[
\varepsilon=(\varepsilon_0,\varepsilon_1,\varepsilon_2)\in\{\pm1\}^3.
]
For each panel, the audit builds a right-handed homogeneous frame
[
F_\varepsilon=
\begin{pmatrix}
e_1&e_2&n&c\\
0&0&0&1
\end{pmatrix},
]
where (c) is the triangle centroid, (e_1) is the normalized first edge, (n) the outward normal, and (e_2=n\times e_1). It records the 12 octahedral-edge DAP hinges and all 12 relative frame transforms.

## Phase-label crosswalk

The eight T101 trigram labels (t\in\{0,\ldots,7\}) are mapped to sign triples by the explicit convention
[
\varepsilon_i(t)=(-1)^{\operatorname{bit}_i(t)}.
]
This is a bijection of labels, not a derivation of physical phase transport. Optional measured phase values are attached as metadata only; they do not rotate the panel frames.

The six planar Vesica/hexagram sectors are deliberately kept separate. No six-to-eight bijection is asserted.

## Checks

Run:
```bash
PYTHONPATH=. python3 scripts/audits/q6_vesica_eight_panel_frame_map.py --t 0.5 --output reports/Q6_VESICA_EIGHT_PANEL_FRAME_MAP.json
PYTHONPATH=. python3 -m unittest tests.test_q6_vesica_eight_panel_frame_map -v
```

The tests check the 8-label bijection, 8 frames, 12 DAP hinges, 12 distinct panel pairs, unit panel edges, right-handed orthonormal frames, and explicit OPEN status of physical phase transport and the six-sector relation.

## Evidence boundary

- **EXACT_COMBINATORIAL:** sign-triple indexing and the incidence enumeration inherited from the source model.
- **NUMERIC:** frame matrices and residual checks at the selected (t).
- **CANDIDATE:** eight trigram labels paired with eight panel labels by a declared bit convention.
- **OPEN:** deriving this convention from T098/T101 geometry, continuous Gray-path frame transport, the six-sector incidence/covering relation, and physical/CAD realization.

This does not prove a global finite-motion theorem, a Vesica-to-Jitterbug dynamical map, or a 64-TG embedding.
