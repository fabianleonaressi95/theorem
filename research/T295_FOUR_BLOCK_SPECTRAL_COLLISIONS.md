# T295 — Four-block spectral collision audit

## Parameter and exact method

Write the coupled operator as
\\[
H(t)=L_{Q_6}+tL_F,\\qquad t=\\gamma_0/\\theta.
\\]
The four invariant sectors are labelled by the eigenvalues of the ordinary
exchange \\(S\\) and the Jitterbug mirror involution \\(g\\), with dimensions
\\(24,12,12,16\\).

The characteristic polynomial of each sector is factored symbolically over
\\(\\mathbb Z[t,\\lambda]\\). The \\(S=+,g=+\\) sector contains **two**
degree-eight moving factors; each of the other sectors contains one.
The audit compares every degree-eight factor across distinct sectors.
Pairwise resultants in \\(\\lambda\\) detect parameters at which two
selected factors share an eigenvalue. The complete factor \\(t^k\\),
corresponding to the uncoupled point \\(t=0\\), is removed. Real roots are
isolated by rational intervals, not floating-point root finding.

## Structural conclusion

There are **two persistent common spectral components**:

1. The second degree-eight factor in the \\(S=+,g=+\\) sector is identical
   to the degree-eight factor in the \\(S=+,g=-\\) sector.
2. The degree-eight factors in the \\(S=-,g=+\\) and
   \\(S=-,g=-\\) sectors are identical.

These are common components for every coupling parameter, not isolated
accidental degeneracies. The first pair was missed by the earlier
one-factor-per-sector assumption; the corrected audit retains both factors.

For every other cross-sector pair of degree-eight factors, the audit records
the exact resultant polynomial and rational isolating intervals for all its
real nonzero roots. These intervals define algebraic collision parameters.
The positive intervals are the relevant candidates when the coupling
\\(t=\\gamma_0/\\theta\\) is constrained to be positive.

## Interpretation limits

A resultant root certifies a common eigenvalue of the two selected factors.
It does not alone distinguish a transverse crossing from tangency, nor
determine the full multiplicity or eigenvector geometry. Those require
local algebraic multiplicity and eigenspace calculations at each root.

## Epistemic status

- **EXACT_CERTIFICATE:** all degree-eight factors, both persistent common
  factors, cross-sector resultants, and rational isolating intervals for all
  real nonzero collision parameters.
- **OPEN:** crossing-versus-tangency classification and eigenspace
  multiplicities at the collision parameters.
- **NUMERIC:** no floating-point approximation is used to define any
  collision parameter; intervals are exact rational isolators.
