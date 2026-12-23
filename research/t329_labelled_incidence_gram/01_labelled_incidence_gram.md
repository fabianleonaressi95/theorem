# T329 — Labelled Stachel incidence-Gram package

## Objective

T328 established that the unlabelled 24-direction Gram matrix is identical
for the octahedral branch M_O and tetrahedral branch M_T. T329 retains the
incidence data discarded by that spectrum:

- 8 panel bodies, each with 3 hinge incidences;
- 12 DAP bodies, each with its paired 2 axis incidences;
- projective Gram blocks for local axis directions;
- distances among the 3 hinge points in each panel frame;
- paired hinge-point separation in each DAP frame.

The M_T records are reconstructed at r=1/4 and transported into the T323
reference body frames using the explicit T324 graph isomorphism and
body-frame alignment.

## Package

For each panel P, store the labelled 3x3 matrix |a_i dot a_j| and the
3x3 hinge-point distance matrix ||c_i-c_j||. For each DAP D, store its
labelled 2x2 projective axis Gram block and the separation of its two
body-local hinge points. This avoids taking dot products between vectors
expressed in unrelated body frames.

## Interpretation

A PASS verifies consistency of the T324 relabelling and frame alignment
at the selected M_T sample. Since that alignment is used in constructing
the comparison, it is not an independent proof that the two branches lie
in the same connected component. A mismatch would localize a discrepancy
to a labelled panel or DAP block. Endpoint multiplicity obstruction and
global M_O-to-M_T connectivity remain OPEN.

**Epistemic status:** NUMERIC_LABELLED_INCIDENCE_PACKAGE_AND_T324_FRAME_COMPARISON;
GLOBAL_COMPONENT_CONNECTIVITY_OPEN.

Run:

    python scripts/audits/t329_labelled_incidence_gram.py
