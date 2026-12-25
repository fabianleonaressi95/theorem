# Exact non-flat BGN–Fano observation connection

**Status:** exact rational certificate for a non-flat discrete connection on
the 1-skeleton of cubical Q6, acting on the 21-dimensional minimal quotient.
This construction avoids the failed odd-reflection action from PR #1956.

## 1. Minimal quotient

Let
\[
\pi:\mathbb Q^{64}\to\mathbb Q^7,\qquad
O=(\pi,\pi K,\pi K^2,\pi K^3,\pi K^4),
\qquad W=\mathbb Q^{64}/N,\quad N=\ker O,
\]
where \(\dim W=21\) and
\[
H=e^{012}-e^{345},\qquad K=\varepsilon(H)+\varepsilon(H)^*.
\]
By construction, \(N\) is \(K\)-invariant and \(N\subseteq\ker\pi\).

## 2. A second canonical operator on the quotient

Define
\[
P=\pi^T\pi\in M_{64}(\mathbb Q).
\]
Since \(N\subseteq\ker\pi\), we have \(P(N)=0\).  Thus both \(K\)
and \(P\) preserve \(N\) and descend to operators \(\bar K,\bar P\)
on \(W\).  This avoids the failed attempt to use an odd coordinate
reflection that did not preserve \(N\).

The seven fibers of \(\pi\) each have eight elements, so
\[
\pi\pi^T=8I_7,\qquad P^2=8P.
\]
Consequently \(P\) is positive semidefinite with spectrum \(\{0,8\}\).
The established BGN spectrum gives
\[
\operatorname{spec}(K)\subseteq\{0,\pm1,\pm\sqrt2\}.
\]
Hence the two transports
\[
A=I+\tfrac12 K,\qquad B=I+\tfrac1{16}P
\]
are positive definite and invertible.  They preserve \(N\), so they
induce positive invertible transports \(\bar A,\bar B\) on \(W\).

## 3. Exact noncommutation and square holonomy

The audit computes over exact rationals
\[
r=\operatorname{rank}\bigl(O(KP-PK)\bigr).
\]
Because \(O\) identifies the quotient \(W\) with its image, this is the
rank of the induced commutator \([\bar K,\bar P]\).  The CI assertion
returns the exact value \(r=14\).

Since
\[
AB-BA=\tfrac1{32}(KP-PK),
\]
the induced transports do not commute.  Put \(A\) on each of the first
three coordinate directions and \(B\) on each of the last three
directions, according to the ordered 3+3 split in \(H\).  Reverse edges
carry inverse transports.  A square using one direction from each block
has holonomy
\[
C=B^{-1}A^{-1}BA.
\]
It is nonidentity exactly when \(A\) and \(B\) do not commute.  The
the exact commutator rank 14 therefore certifies nonzero square curvature
on the 21-dimensional quotient.

## 4. Global parallel sections: exact joint-kernel computation

A section is globally parallel for this constant-direction edge assignment
exactly when it is fixed by both transports. Since
\(A=I+K/2\) and \(B=I+P/16\), this is equivalent to
\(\bar K v=0\) and \(\bar P v=0\). The audit forms the stacked rational
constraint matrix
\[
S=\begin{bmatrix}OK\\OP\end{bmatrix}.
\]
Because \(N=\ker O\) is killed by both induced constraints, the common
kernel on the quotient has dimension
\[
\dim\ker(\bar K)\cap\ker(\bar P)
=21-\operatorname{rank}(S).
\]
The audit reports this exact dimension without constructing the much larger
full graph-gradient matrix. This is the space of global parallel sections
of the graph connection; it is not being identified with the cohomology of
a flat local system, since the connection is curved.

## 5. Scope and epistemic status

| Statement | Status |
|---|---|
| \(P\) annihilates \(N\) | **PROVED** from \(N\subseteq\ker\pi\) |
| \(K\) preserves \(N\) | **PROVED** by the minimal quotient construction |
| \(A,B\) are positive and invertible | **PROVED** from their spectra |
| \([\bar K,\bar P]\ne0\) | **EXACT_CERTIFICATE**: rational rank exactly 14 |
| Mixed-block square holonomy is nonidentity | **PROVED** |
| The edge assignment is a face-poset local system | **NO**; curvature forbids this |
| The connection is physically derived | **OPEN** |

The 3+3 grouping is inherited from the ordered triples in \(H\).  No
preferred individual direction inside either triple is asserted.  The model
is a mathematically defined graph connection, not a derivation of Kerr,
optical, PSU, or experimental physics.

## 6. Reproducibility

\x60\x60\x60bash
python -m scripts.audits.q6_bgn_observation_commutator_curvature
python -m unittest discover -s tests -p 'test_q6_bgn_observation_commutator_curvature.py'
\x60\x60\x60
