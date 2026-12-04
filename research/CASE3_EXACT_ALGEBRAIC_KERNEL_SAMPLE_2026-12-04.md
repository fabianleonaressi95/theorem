# Exact algebraic Case-3 kernel sample

**Target:** Issue #768  
**Input:** the exact phase-cycle matrix from PR #816 and the rank-15 criterion from PR #821  
**Status:** exact algebraic certificate at one rational parameter pair; global feasibility remains open

## Exact computation

At
\[
s_C=\frac12,\qquad s_D=\frac13,
\]
the phase-cycle matrix is rebuilt without floating-point coordinates. Its entries lie in
\[
\mathbb Q(\sqrt2,\sqrt3).
\]
For each of the 256 chirality patterns, the implementation computes the nullspace over that exact algebraic number field. When the rank is 15, it compares the eight quantities
\[
\|k_p\|^2=k_{2p}^2+k_{2p+1}^2,\qquad p=0,\ldots,7,
\]
by exact field equality. No SVD, tolerance, or approximate zero test is used.

The rank-15 necessary-and-sufficient criterion is
\[
\|k_0\|^2=\cdots=\|k_7\|^2>0.
\]
At the stated rational sample, all 256 patterns have rank 15 and none satisfies this equality. Thus the exact sample has no unit-phase lift for any chirality assignment.

## What this does and does not establish

This is a genuine exact exclusion at the single parameter pair \((1/2,1/3)\). It is not a global nonexistence result: it does not exclude roots at other positive parameter pairs, nor does it settle rank-deficient strata elsewhere. The next global step remains symbolic elimination in \(\mathbb Q(s_C,s_D,\sqrt2,\sqrt3)\), followed by real-algebraic certification of the common zero set and separate treatment of rank drops.

**Epistemic label:** EXACT_ALGEBRAIC_SAMPLE_CERTIFICATE; GLOBAL_REAL_FEASIBILITY_OPEN.
