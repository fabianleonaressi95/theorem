# T386.18 — Corrected exterior-basis convention in the global exchange lift

## Diagnosis

T386.17 constructed the global fibre exchange using integer bitmask positions.
However, T386.14 constructs its fibre matrices W_k and K_T in the ordering
(), (0),(1),...,(5), (0,1),(0,2),... obtained by grouping subsets by degree
and then lexicographically. The bitmask index and this degree-grouped subset
index are not the same.

Thus T386.17 combined two individually orthogonal representations written
in different basis orders. Its J^2=I and J^T J=I checks did not detect the
mismatch, while the conjugation checks were invalid.

## Correction

T386.18 constructs the signed exterior lift by mapping each subset tuple
through the coordinate permutation and looking up the target tuple in the
same subset index used by the fibre matrices. It verifies locally
S K_T S^{-1}=-K_T before assembling the global lift.

The global audit recomputes J^2=I, J^T J=I, J G_T J^{-1}=-G_T, and
tests whether J D J^{-1}=D.

A nonzero final Dirac commutator after this correction is not a basis-order
artifact; it must be analyzed as a separate covariance issue involving
the edge transports and the cubical cell action.

## Numerical diagnostics

The script repeats eight smallest-magnitude Ritz pairs for D and D+G_T.
They are numerical diagnostics, not exact kernel certificates.

## Status

- EXACT_CERTIFICATE: common basis convention and local/global signed
  permutation identities, if the sparse checks pass.
- NUMERIC: Dirac commutator norm and Ritz residuals.
- OPEN: exact global kernel, multiplicities, parity decomposition,
  and complete spectrum.

Run:
python scripts/audits/q6_bgn_global_dirac_exchange_kernel_corrected.py
