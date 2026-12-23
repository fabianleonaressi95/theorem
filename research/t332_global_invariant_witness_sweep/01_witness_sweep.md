# T332 — Global invariant witnesses across the M_T parameter

## Objective

T331 separated the reference M_O representative from M_T at r=1/4 using
global cross-body invariants of the 24 hinge lines. T332 records an explicit
entry-level scalar witness and checks whether separation persists over a
finite set of M_T parameter values.

## Method

For each r in {0.05, 0.125, 0.25, 0.375, 0.49}:

1. Reconstruct the 24 M_T hinge lines in the T324-aligned common body frame.
2. Check point and axis agreement from the two incident body poses.
3. Compare all four 24x24 T331 matrices against the fixed M_O reference.
4. Record the matrix, row/column, incidence-label pair, two entries, absolute
   difference, and ratio of the maximum difference to the numerical tolerance.

The four matrices are the point-distance matrix, projective axis Gram,
point-to-axis distance matrix, and line-to-line distance matrix.

## Interpretation boundary

A PASS means that the two sampled representatives are separated by at least
one recorded matrix entry at every listed r, while the reconstructed hinges
are internally consistent to the prescribed numerical tolerance. The witness
is explicit and reproducible, but its values are still floating-point outputs
of the pose reconstruction and frame alignment.

**Epistemic status:** exact finite incidence bookkeeping; NUMERIC parameter
sweep and scalar witnesses; symbolic exactness for the witness and global
component connectivity remain OPEN. The finite sweep does not prove separation
for every r, and it does not prove that the two families lie in different
connected components.

Run:

`python scripts/audits/t332_global_invariant_witness_sweep.py`
