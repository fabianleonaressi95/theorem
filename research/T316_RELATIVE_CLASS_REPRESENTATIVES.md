# T316 — Explicit representatives of the relative homology classes

Let X = ∂I⁶ and K = ∂I³_L × ∂I³_R. The complement of K in the
cellular boundary splits into two disjoint families:
A = ∂I³_L × I³_R and B = I³_L × ∂I³_R. In the relative quotient,
a cell outside K belongs to exactly one family, and its boundary can
only remain in that family or fall into K. Therefore
C_*(X,K) = C_*(A,K) ⊕ C_*(B,K).

Each side has relative chain ranks (0,0,0,8,12,6) in degrees 0..5,
with exact differential ranks rank(d₄)=7 and rank(d₅)=5. Thus each
side contributes one free generator in degrees 3 and 5.

## Explicit degree-3 representatives

Use the canonical coordinate orientation. The following single 3-cells
are relative cycles:
\[
z^A_3=[(-1,-1,-1;0,0,0)],\qquad
z^B_3=[(0,0,0;-1,-1,-1)].
\]
Their boundaries are contained in K, so they vanish in the relative
chain complex. The exact audit constructs a primitive integral
3-cocycle on each side (a left-null vector for d₄) whose pairing with
the displayed cycle is ±1. This certifies that each is a primitive
generator of its side's H₃, not merely a nonzero cycle.

## Explicit degree-5 representatives

Let ∂I³ denote the outward-oriented cubical boundary chain
\[
\partial I^3=\sum_{i=1}^{3}(-1)^{i-1}
\bigl([x_i=+1]-[x_i=-1]\bigr).
\]
Then
\[
z^A_5=(\partial I^3_L)\times I^3_R,\qquad
z^B_5=I^3_L\times(\partial I^3_R).
\]
Each is an explicit sum of six oriented 5-cells. Its boundary is
supported on K, hence it is a relative cycle. On each side d₅ has
rank 5 in a rank-6 group, so its kernel is rank one; the displayed
six-term chain is primitive and spans that kernel.

The two side complexes have disjoint relative cell bases, so the two
degree-3 representatives and the two degree-5 representatives give
the direct-sum basis
\[
H_3(X,K)\cong\mathbb Z[z^A_3]\oplus\mathbb Z[z^B_3],\qquad
H_5(X,K)\cong\mathbb Z[z^A_5]\oplus\mathbb Z[z^B_5].
\]

## Epistemic status

Cell lists, orientations, relative-cycle checks, exact rational ranks,
and primitive pairings are EXACT_COMBINATORIAL. The direct-sum
interpretation follows from the relative cellular splitting into the
two sides. This is still a relative result for the specified embedding;
it does not assert a global Q6 chain equivalence.
