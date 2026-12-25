# Exact S3-equivariant curved edge connection on the minimal BGN quotient

**Status:** exact algebraic certificate for a non-flat discrete connection on the
1-skeleton of the standard 6-cube, with coefficient space the 21-dimensional
minimal BGN/Fano quotient.  This is not a cellular local system on the full
face poset and is not claimed to be physically derived.

## 1. Why the previous construction had to be flat

The rank-21 face-poset object in PR #1952 was defined by restrictions
\[
\rho_{\sigma\le\tau}=g_\tau g_\sigma^{-1}.
\]
The composition law telescopes, so every face-poset loop has identity
holonomy.  That construction is correctly a flat, gauge-trivial local system.
A nonzero plaquette curvature cannot be added while retaining those same
functorial face-poset restriction identities.

The new object is different: it is a discrete connection on the **edge graph**
\(Q_6^{(1)}\).  It assigns invertible transports to oriented edges, with
inverse transport on reversed edges.  Square holonomy is now allowed to be
nontrivial.

## 2. A symmetry group that descends to the 21-dimensional quotient

Recall
\[
\pi:\mathbb Q^{64}\to\mathbb Q^7,\qquad
O=(\pi,\pi K,\pi K^2,\pi K^3,\pi K^4),
\qquad W=\mathbb Q^{64}/\ker O,
\]
where \(\dim W=21\) and
\[
H=e^{012}-e^{345},\qquad K=\varepsilon(H)+\varepsilon(H)^*.
\]

Let \(S_3\) act diagonally on the two triples of bit coordinates:
the same permutation \(p\in S_3\) is applied to \(x\in\mathbb F_2^3\)
and \(y\in\mathbb F_2^3\).  On the difference label
\(x+y\), this induces the corresponding permutation of the seven nonzero
Fano labels.  On the oriented 3-form,
\[
p(H)=\operatorname{sgn}(p)H,
\]
so the induced permutation \(T_p\) on the 64 basis states obeys
\[
K T_p=\operatorname{sgn}(p)T_pK.
\]
Consequently the 35-dimensional observability coordinates transform by
\[
O T_p=M_p O,\qquad
M_p=\operatorname{diag}
(P_p,\operatorname{sgn}(p)P_p,
P_p,\operatorname{sgn}(p)P_p,P_p),
\]
where \(P_p\) is the permutation matrix on the seven nonzero Fano labels.
The audit checks this identity exactly for the two generators
\[
R=(0\ 1\ 2),\qquad S=(0\ 1).
\]
It follows that \(\ker O\) is invariant under both generators and hence
under all of \(S_3\).  Thus both induce invertible maps on \(W\).
Because the state permutations are orthogonal and preserve \(\ker O\),
the induced maps are orthogonal for the quotient inner product.

## 3. Edge transports and exact curvature

Choose the following explicit graph connection, constant on each coordinate
direction:
- direction 0: transport \(\bar R\);
- direction 1: transport \(\bar S\);
- directions 2 through 5: identity;
- reverse edges: inverse transport.

The first two transports are not commuting.  Around a coordinate square
spanned by directions 0 and 1, with oriented path
\(+0,+1,-0,-1\), the holonomy is
\[
C=S^{-1}R^{-1}SR.
\]
In \(S_3\), this is a nonidentity 3-cycle, so \(C^3=I\).  The exact audit
also checks the induced quotient defect
\[
\operatorname{rank}\bigl(O(T_C-I)\bigr)>0.
\]
This rank is the rank of \(\bar C-I_W\), because \(O\) is surjective
onto the quotient coordinates.  Hence the plaquette curvature is genuinely
nonzero on the 21-dimensional coefficient space, not merely on the original
64-dimensional representation.

The test reports the exact defect rank.  No numerical approximation is used.

## 4. What is proved and what remains open

| Claim | Status |
|---|---|
| Diagonal \(S_3\) preserves \(\ker O\) | **PROVED by exact intertwining** |
| The induced \(R,S\) are invertible orthogonal maps on \(W\) | **PROVED** |
| The coordinate-square holonomy has order 3 | **PROVED** |
| The induced square holonomy is nonidentity on \(W\) | **EXACT_CERTIFICATE** |
| The edge connection is non-flat | **PROVED** |
| It is a face-poset cellular local system | **FALSE / NOT CLAIMED** |
| The assignment of \(R,S\) to directions 0,1 is canonical | **OPEN** |
| A physical metric/action derives this connection | **OPEN** |
| The connection models Kerr, optics, PSU, or an experiment | **NOT CLAIMED** |

The construction is therefore a rigorous existence result: the minimal BGN
quotient admits a non-flat, symmetry-generated discrete edge connection.
It does not yet identify a preferred physical connection.  A future geometric
step must derive the assignment of transports to cube directions from
additional data rather than choosing it.

## 5. Reproducibility

Run:
\x60\x60\x60bash
python scripts/audits/q6_bgn_s3_curved_edge_connection.py
python -m pytest -q tests/test_q6_bgn_s3_curved_edge_connection.py
\x60\x60\x60

All linear algebra is exact over the integers/rationals; the implementation
uses only the Python standard library plus the existing exact quotient audit.
