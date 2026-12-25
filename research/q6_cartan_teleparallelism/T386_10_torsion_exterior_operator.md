# T386.10 — Exterior-algebra torsion operator and exchange-odd coupling

## From the Q6 coframe to a torsion 3-form

T386.9 defines the discrete coframe on each positive edge. Its plaquette
torsion has one output index and two antisymmetric edge indices. Lowering
the output index with the Euclidean metric gives a totally antisymmetric
3-tensor. In the constant coordinate frame this is the 3-form
\[
H_\tau=\tau\,(e^0\wedge e^1\wedge e^2
                 -e^3\wedge e^4\wedge e^5).
\]
The sign difference is exactly the one imposed between the two 3-coordinate
blocks in T386.9.

## A natural local operator

On the exterior coefficient fibre
\[
\mathscr S=\Lambda^*(\mathbb R^6)^*,\qquad \dim\mathscr S=2^6=64,
\]
define exterior multiplication \(\varepsilon(H)\) and its Euclidean
adjoint \(\iota(H)=\varepsilon(H)^*\). The candidate torsion operator is
\[
K_T=\varepsilon(H)+\iota(H).
\]
It is self-adjoint and changes form degree by \(+3\) or \(-3\). This is
a natural algebraic action of the torsion 3-form on the exterior module.
It is not yet asserted to be the Bochner–Weitzenböck curvature endomorphism
of a specified global connection.

## Exchange parity

Let \(S\) exchange the two coordinate blocks, with its induced signed
action on exterior products. Then
\[
S(e^{012})=e^{345},\qquad S(e^{345})=e^{012},
\qquad S(H_\tau)=-H_\tau.
\]
Naturality of exterior multiplication and its adjoint gives
\[
S K_T S^{-1}=-K_T.
\]
Therefore, for \(P_\pm=(I\pm S)/2\),
\[
P_+K_TP_+=P_-K_TP_-=0.
\]
The operator exchanges the two exchange-parity sectors. In this local
exterior fibre the dimensions are \(32+32\), not the \(36+28\) split
of scalar functions on Q6. These are different representations of the
same block-swap group and must not be identified.

## Exact audit

`scripts/audits/q6_torsion_exterior_operator.py` constructs the signed
64-by-64 exterior lift and the integer matrix of \(K_T\). It verifies
exactly:
- \(S^2=I\) and \(S^TS=I\);
- \(K_T^T=K_T\);
- \(SK_TS^{-1}=-K_T\);
- both diagonal parity blocks vanish;
- the local fibre parity dimensions are \((32,32)\).

The script also reports the exact rank and trace of \(K_T^2\).

## Scope

This supplies a concrete, exchange-odd torsion action on a local coefficient
fibre derived from the T386.9 torsion 3-form. It is the first explicit
operator-level bridge from the Q6 teleparallel coframe to the parity
selection rule.

Still open:
1. globalize \(\mathscr S\) over Q6 and specify edge parallel transports;
2. define the coupled covariant exterior derivative and its adjoint;
3. derive, rather than posit, the precise torsion term in the
   Bochner–Weitzenböck identity;
4. compare the induced operator on global sections with the 36/28 scalar
   vertex-function split and the 53/58 split in \(H^2(Q_6)\);
5. only then interpret any channel mixing in binocular variables.

**Epistemic status:** **EXACT_CERTIFICATE** for the finite-dimensional
exterior-algebra identities; **OPEN** for the global geometric
Bochner–Weitzenböck derivation and binocular interpretation.
