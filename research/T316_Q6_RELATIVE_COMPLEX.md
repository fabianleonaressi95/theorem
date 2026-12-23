# T316 — Relative homology of the Q6 product subcomplex

## Setup

Let \(X=\partial I^6\cong S^5\) and
\(K=\partial I^3_L\times\partial I^3_R\cong S^2\times S^2\).
A cell belongs to K exactly when it has at least one fixed coordinate in
each triple {1,2,3} and {4,5,6}. This is the particular subcomplex inclusion
already audited in T316, not a global Q6 chain equivalence.

## Exact relative chain groups

The ambient boundary f-vector is (64,192,240,160,60,12), while K has
f-vector (64,192,240,144,36,0). Thus the relative chain group ranks in
degrees 0 through 5 are (0,0,0,16,24,12).

For free coordinates i_1 < ... < i_k, use the standard oriented cubical
boundary
\[
\partial[c]=\sum_{j=1}^k(-1)^{j-1}
([c_{i_j=+1}]-[c_{i_j=-1}]).
\]
Faces in K are projected to zero in the relative quotient. The audit
constructs the integer matrices entry by entry and certifies
rank_Q(d_4)=14, rank_Q(d_5)=10, and d_4 d_5=0. Ranks use exact rational
Gaussian elimination, not floating point arithmetic.

## Relative homology

The long exact sequence of (X,K) determines the integral groups. We have
H_4(K)=Z, H_2(K)=Z^2, H_0(K)=Z, and the other positive-degree homology
groups of K vanish. Also X is S^5 and H_0(K)->H_0(X) is an isomorphism.
Exactness gives
\[
H_3(X,K)\cong H_2(K)\cong\mathbb Z^2,
\]
and
\[
0\to H_5(X)\cong\mathbb Z\to H_5(X,K)
\to H_4(K)\cong\mathbb Z\to0.
\]
The short exact sequence splits because its quotient is free. Hence
H_5(X,K)=Z^2. Exactness also gives H_4(X,K)=0 and all other relative
groups vanish:
\[
H_k(X,K)=
\begin{cases}
\mathbb Z^2,&k=3,5,\\
0,&\text{otherwise.}
\end{cases}
\]
The relative Betti vector is (0,0,0,2,0,2), and
\[
\chi(X,K)=\chi(X)-\chi(K)=0-4=-4.
\]
This agrees with the chain Euler characteristic -16+24-12=-4.

## Reproducibility

Run:
- python scripts/audits/t316_q6_relative_complex.py
- python -m unittest tests.test_t316_q6_relative_complex -v

The audit is exact combinatorial evidence for the relative differentials;
the integral homology identification is justified by the long exact
sequence of the topological pair. No numerical approximation or Lean
formalization is claimed.
