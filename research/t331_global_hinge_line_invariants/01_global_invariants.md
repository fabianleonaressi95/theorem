# T331 — Global cross-body hinge-line invariants

T330 found that the body-wise scalar package retains the full order-48 cube
symmetry and does not distinguish the sampled representatives. T331 therefore
moves to invariants of all 24 hinge lines in one common assembly frame.

For each incidence, the panel and DAP poses independently reconstruct the
hinge point and hinge direction. The audit first checks their agreement, then
forms four 24x24 matrices:

- pairwise hinge-point distances;
- absolute pairwise direction cosines (projective axis Gram);
- point-to-axis distances;
- line-to-line distances.

These quantities are invariant under one common rigid motion of the complete
assembly and retain cross-body spatial information discarded by T330.

**Epistemic boundary:** the incidence counts are exact finite bookkeeping;
the pose-derived matrices and their comparison are numerical at M_T parameter
r=1/4. A mismatch distinguishes these sampled representatives by this package;
agreement does not prove connectedness. Global continuation remains OPEN.

Run: `python scripts/audits/t331_global_hinge_line_invariants.py`
