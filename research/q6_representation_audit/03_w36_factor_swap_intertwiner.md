# T316/Q6 — exact factor-swap intertwiner on the 36D block

## Result

Using the four archived generator matrices for the 36-dimensional representation
W36, solve the twisted intertwining equations over GF(2):
\[
\rho_W(g_i)T=T\rho_W(g_{\sigma(i)}),\qquad \sigma=(1\ 3)(2\ 4).
\]
The independent exact audit finds:
- dim Hom_G(W36,W36^S) = 1;
- the unique nonzero intertwiner has rank 36;
- its square is the identity;
- after transport through the archived rank-36 tensor intertwiner P,
  \[
  TP=PF_6,
  \]
  where F6(u tensor v)=v tensor u;
- rank(F6-I)=15, so the tensor-flip Jordan type over GF(2) is
  J2^15 plus J1^6.

This is an exact matrix calculation over GF(2), with no floating-point arithmetic.

## Crucial scope distinction

**Established:** the abstract 36D G-module is isomorphic to its factor-swap
twist, and the unique nonzero intertwiner is the tensor flip in the archived
tensor coordinates. It is an involution.

**Still OPEN:** this does not prove that the particular 36D subspace selected
by the earlier decomposition Q=6+6+6+6+36 is invariant under the actual
60D quotient operator S_Q. To establish that, the repository must archive a
basis/inclusion B36 of that summand in the quotient and verify
\[
S_Q B_{36}=B_{36}T.
\]
The next certificate must export that inclusion from the original GAP
decomposition (or reconstruct it independently). Until then, the 15+6 Jordan
calculation is a certified tensor-model prediction, not yet a restriction
calculation for the actual 60D quotient.

## Reproducibility

Run Python unittest discovery in
research/q6_representation_audit/independent_checker/tests.

Inputs:
- independent_checker/data/Q6_REP_001_generators.json;
- scripts/Q6_REP_001_intertwiner_P.g.

Epistemic status: **EXACT_CERTIFICATE relative to the archived generator matrices
and archived tensor intertwiner**. Stability of the embedded 36D summand remains
**OPEN**.
