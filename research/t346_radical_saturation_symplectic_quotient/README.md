# T346 — Integral radical and induced symplectic quotient

## Question

T345 certifies an integral orthogonal direct sum with a rank-22
complement whose alternating form has rank 16 and radical rank 6.
T346 determines the radical as an integral lattice and classifies the
induced form on the free quotient.

## Exact construction

Let (J_cin M_{22}(mathbb Z)) be the T345 restricted alternating
matrix. Compute a full Smith decomposition over (mathbb Z):
[
S J_c V = D,
]
where both (S) and (V) are unimodular. The last six columns of (V)
give an integral basis (K) of (ker(J_c:mathbb Z^{22}	omathbb
Z^{22})). Because (V) is unimodular, this is the full kernel lattice,
not a finite-index sublattice of the rational kernel.

The first sixteen columns (Q) complete (K) to a unimodular basis:
[
[Q K]=V,qquad det(V)=pm1.
]
Thus (mathbb Z^{22}/K) is free of rank 16, represented by (Q).
Since (K) is the radical, the alternating form descends to
[
J_q=Q^T J_c Q.
]
The audit verifies that (J_q) has full rank 16 and computes its
Smith invariants exactly.

## Classification

The 16 Smith invariants occur in equal adjacent pairs. The eight
symplectic elementary divisors are expected to be
[
21, 273, 6825, 81900, 81900, 163800, 163800, 163800.
]
Their divisibility chain holds. The quotient is therefore nondegenerate
over (mathbb Q), but not unimodular over (mathbb Z); its finite
discriminant is retained.

## Epistemic status

- **EXACT_CERTIFICATE:** saturated integral radical of rank 6;
  unimodular splitting of radical and quotient basis; induced
  nondegenerate rank-16 alternating form; Smith and symplectic
  elementary divisors.
- **Not proved:** a unimodular symplectic form on the quotient or
  elimination of the finite discriminant.
- No Lean formalization, rational rescaling, or merge is part of T346.
