# T295 — Four-block spectral collision audit

## Parameter and exact method

Write the coupled operator as
\[
H(t)=L_{Q_6}+tL_F,\qquad t=\gamma_0/\theta.
\]
The four invariant sectors are labelled by the eigenvalues of the ordinary
exchange \(S\) and the Jitterbug mirror involution \(g\), with dimensions
\(24,12,12,16\).

For each sector, the degree-eight moving characteristic factor is computed
symbolically over \(\mathbb Z[t,\lambda]\). Pairwise resultants in
\(\lambda\) detect parameters at which two such factors share an
eigenvalue. The factor \(t^k\), corresponding to the uncoupled point
\(t=0\), is removed. Real roots are isolated by rational intervals, not
floating-point root finding.

## Structural conclusion

The \((S=-,g=+)\) and \((S=-,g=-)\) sectors have an identical moving
degree-eight factor. This is a persistent common spectral component for
every coupling parameter, not an isolated accidental degeneracy.

For every other pair of moving degree-eight factors, the audit records the
exact resultant polynomial and rational isolating intervals for all its
real nonzero roots. These intervals define algebraic collision parameters.
The positive intervals are the relevant candidates when the coupling
\(t=\gamma_0/\theta\) is constrained to be positive.

## Interpretation limits

A resultant root certifies a common eigenvalue of the two selected factors.
It does not alone distinguish a transverse crossing from tangency, nor
determine the full multiplicity or eigenvector geometry. Those require
local algebraic multiplicity and eigenspace calculations at each root.

## Epistemic status

- **EXACT_CERTIFICATE:** characteristic factors, pairwise resultants, and
  rational isolating intervals for all real nonzero collision parameters.
- **OPEN:** crossing-versus-tangency classification and eigenspace
  multiplicities at the collision parameters.
- **NUMERIC:** no floating-point approximation is used to define any
  collision parameter; intervals are exact rational isolators.
