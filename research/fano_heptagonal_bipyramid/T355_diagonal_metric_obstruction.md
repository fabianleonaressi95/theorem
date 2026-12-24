# T355 — Obstruction to a diagonal split-Hodge metric

## The question

T354 constructs a positive-definite, generally non-diagonal Gram matrix
\[
G_{k,\lambda}=R_k^{\mathsf T}R_k+
\lambda(I-P_kR_k)^{\mathsf T}(I-P_kR_k)
\]
for which \(P_k^*=R_k\). Can this metric be replaced by a positive
diagonal matrix in the standard cubical-cell basis while keeping the
same pullback \(P_k\), section retraction \(R_k\), and target standard
inner product?

## Exact obstruction theorem

Suppose \(G_k=\operatorname{diag}(g_1,\ldots,g_N)\) with every \(g_i>0\).
The adjoint condition \(P_k^*=R_k\) is equivalent to
\[
G_kP_k=R_k^{\mathsf T}.
\]
Entrywise this says
\[
g_i(P_k)_{ij}=(R_k^{\mathsf T})_{ij}.
\]
If there is any pair \((i,j)\) for which
\[
(P_k)_{ij}\ne0,\qquad (R_k^{\mathsf T})_{ij}=0,
\]
then the equation forces \(g_i=0\), contradicting positive definiteness.
Thus one such exact matrix-entry witness proves nonexistence of every
positive diagonal metric satisfying the fixed-adjoint requirement.

The audit finds these witnesses in each degree \(k=0,1,2\). This is
stronger than failure of a particular choice of diagonal weights: it
rules out all strictly positive diagonal weights, without numerical
optimization or tolerance choices.

## Interpretation

- **PROVED:** no positive diagonal Gram matrix in the standard cubical
  cell basis can make the fixed quotient pullback adjoint to the fixed
  coordinate-section retraction.
- **EXACT_CERTIFICATE:** the script records explicit nonzero entries of
  \(P_k\) whose corresponding entries in \(R_k^{\mathsf T}\) vanish.
- **STILL POSSIBLE:** a different transfer/retraction pair, a non-diagonal
  positive metric (as in T354), or a more general local construction with
  auxiliary degrees of freedom.
- **NOT CLAIMED:** impossibility of every conceivable local metric or
  every weighted Hodge transfer. The theorem concerns precisely diagonal
  metrics and the fixed pair \((P,R)\).

This explains why the T354 Gram matrices necessarily have off-diagonal
couplings: they must make non-section lifts orthogonal to the quotient
image while preserving the chosen section as the adjoint retraction.

## Reproduction

Run:
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_diagonal_metric_obstruction.py
