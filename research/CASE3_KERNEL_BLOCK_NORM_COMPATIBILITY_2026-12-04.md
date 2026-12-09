# Case-3 kernel block-norm compatibility

**Target:** Issue #768  
**Input:** the merged 15 x 16 phase-cycle matrix from PR #816  
**Status:** numerical compatibility screen; no global feasibility or nonexistence theorem

## Rank-15 reduction

Let M(s_C,s_D,sigma) have rank 15 and let k span its one-dimensional kernel.
Write k=(k_0,...,k_7), with k_p in R^2. Every phase vector in the kernel is
x=t k. The eight phase constraints |x_p|^2=1 can hold for one common scalar t
if and only if

    |k_0|^2 = |k_1|^2 = ... = |k_7|^2 > 0.

Thus the rank-15 case is exactly equivalent to seven scale-invariant
compatibility equations

    F_p = |k_p|^2 - |k_0|^2 = 0, p=1,...,7.

The implementation computes a numerical SVD generator and divides the eight
squared block norms by their mean. It reports the seven normalized differences.
This avoids selecting a particular minor, but it is not an exact symbolic
kernel representation.

## Rank-deficient case

If rank(M) <= 14, dim ker(M) >= 2. A single SVD null vector is not sufficient:
the question becomes whether the kernel subspace intersects

    S^1 x S^1 x ... x S^1  (eight factors).

The implementation explicitly defers these cases instead of treating a
rank-deficient kernel vector as a feasibility test.

## Reproducible screen

Run:

    python scripts/audit_vesica_jitterbug_case3_kernel_block_norms.py

The script checks all 256 chirality patterns at the two generic parameter
samples and two diagonal samples used by the phase-cycle reduction. It reports
rank distributions and the minimum, median and maximum block-norm residual
among rank-15 patterns.

A zero residual at a sampled point is a candidate compatible kernel; it must
still be checked for a nonzero common block norm and reconstructed into panel
centres/joints. A positive residual at finitely many samples does not exclude
solutions elsewhere in the (s_C,s_D) domain.

## Exact elimination still outstanding

For a symbolic proof, one must construct a rational/algebraic kernel generator
from signed 15 x 15 minors (or an equivalent fraction-free elimination),
clear denominators, and impose the seven polynomial block-norm equations.
Their common positive-real zero set must then be certified, for each chirality
pattern, together with the exceptional rank-drop strata. The present code does
not perform that symbolic elimination and does not prove nonexistence.

**Epistemic label:** NUMERICALLY_VERIFIED_KERNEL_BLOCK_NORM_SCREEN;
EXACT_FEASIBILITY_OPEN.
