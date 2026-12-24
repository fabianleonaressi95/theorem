# T295 — Jitterbug mirror spectral commutant

## Scope

This note checks whether the mirror involution found in the equivariant
Jitterbug/Q6 lift is a symmetry of the existing coupled Dirichlet operator.
The calculation is exact over the integers: it constructs both graph
Laplacians as integer matrices and checks permutation conjugacy entrywise.

## State space and involutions

The state space is \(X=\mathbb F_2^3\times\mathbb F_2^3\), with 64 states.
Let \(P\) exchange coordinates 1 and 2 in each three-bit block. Define

\[
S(a,b)=(b,a),\qquad g(a,b)=(P b,P a).
\]

Both are involutions and they commute. The mirror action \(g\) has eight
fixed states, hence its characteristic-zero eigenspaces have dimensions
\(36\) and \(28\). The ordinary exchange \(S\) has the same dimensions,
but is not the same operator.

The joint character traces are
\[
\operatorname{tr}(S)=8,\quad \operatorname{tr}(g)=8,\quad
\operatorname{tr}(Sg)=16.
\]
Consequently the four simultaneous eigenspace dimensions, in the order
\((S,g)=(+,+),(+,-),(-,+),(-,-)\), are
\[
\boxed{24,\ 12,\ 12,\ 16}.
\]

## Dirichlet operator

Let \(L_{Q_6}\) be the Hamming-cube graph Laplacian. Let \(L_F\) be the
21-edge overlay joining \((a,0)\) to \((0,b)\) exactly when
\(a,b\ne0\) and \(a\cdot b=0\). For
\[
H(\theta)=L_{Q_6}+\frac{\gamma_0}{\theta}L_F,
\]
the audit verifies exactly that
\[
g^{-1}L_{Q_6}g=L_{Q_6},\qquad
g^{-1}L_Fg=L_F.
\]
The same is true for \(S\). Thus both symmetries commute coefficientwise
with \(H(\theta)\), for every scalar coupling for which the expression is
defined. In particular, the four joint sectors are invariant subspaces of
the coupled operator.

The integer traces are \(\operatorname{tr}L_{Q_6}=384\) and
\(\operatorname{tr}L_F=42\), consistent with 192 cube edges and 21
overlay edges.

## Epistemic status

- **EXACT_CERTIFICATE:** graph counts, involution identities, fixed-point
  counts, joint eigenspace dimensions, and both Laplacian commutators.
- **OPEN:** characteristic polynomials and closed-form spectra of
  \(H(\theta)\) restricted to the four joint sectors.
- **MODEL_DEPENDENT:** any physical interpretation of these spectral blocks.
  
This is a finite combinatorial/spectral symmetry result, not a derivation of
a physical mechanism from the Jitterbug geometry.
