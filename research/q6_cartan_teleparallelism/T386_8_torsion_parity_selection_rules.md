# T386.8 — Exchange-parity selection rules for candidate torsion operators

## Purpose

T386.8 isolates the exact algebraic question that must be answered before
claiming that Cartan torsion couples the symmetric and antisymmetric sectors.
It does **not** invent or identify a torsion endomorphism on B7 or Q6.

Let J be the pole/block exchange involution on a finite-dimensional cochain
space, so J^2=I. Over Q define

\[
P_+=\frac{I+J}{2},\qquad P_-=\frac{I-J}{2}.
\]

These are complementary idempotents. Every linear operator K has the unique
conjugation-parity decomposition

\[
K_{\mathrm{ev}}=\frac12(K+JKJ),\qquad
K_{\mathrm{odd}}=\frac12(K-JKJ),\qquad
K=K_{\mathrm{ev}}+K_{\mathrm{odd}}.
\]

The two parts satisfy

\[
JK_{\mathrm{ev}}J=K_{\mathrm{ev}},\qquad
JK_{\mathrm{odd}}J=-K_{\mathrm{odd}}.
\]

## Selection rules

For the even part,

\[
P_+K_{\mathrm{ev}}P_-=P_-K_{\mathrm{ev}}P_+=0.
\]

It preserves the two exchange-parity sectors. For the odd part,

\[
P_+K_{\mathrm{odd}}P_+=P_-K_{\mathrm{odd}}P_-=0.
\]

It exchanges them. Thus the phrase “torsion couples left and right” is not
yet a theorem: it would require deriving a specific operator K_T from the
Cartan/coframe data and proving that its induced exchange law is odd. If the
derived operator is even, it preserves parity instead.

## Exact dimensions already fixed by T386.6

For the original weighted B7 sheaf cochain spaces, the dimensions are:

| Degree | + sector | - sector |
|---|---:|---:|
| C^0 | 8 | 1 |
| C^1 | 14 | 7 |
| C^2 | 7 | 7 |

The unique degree-two harmonic class of B7 is odd. For Q6, the previously
computed oriented-cell Lefschetz certificate gives

\[
\dim H^2(Q_6)_+=53,\qquad \dim H^2(Q_6)_-=58.
\]

These are distinct spaces and should not be conflated with the 36/28 split
of the 64-dimensional vertex-function representation.

## Hodge compatibility

If J is an isometry and commutes with the differential, it commutes with the
adjoint differential and hence with the Hodge Laplacian. This is the reason
the Hodge decomposition can be performed separately in the two parity
sectors. It does not imply that an arbitrary operator K_T commutes with the
Laplacian.

A genuine Bochner–Weitzenböck formula must still be derived from a specified
connection and coframe. Its curvature and torsion terms must be transformed
under J using the induced action on tangent/coframe indices, coefficient
fibres, and form degree. The sign cannot be read off from the fact that
torsion is vector-valued and has form degree two.

## Exact audit

`scripts/audits/q6_b7_torsion_parity.py` verifies over Q:

- the B7 degree-one and degree-two exchange projectors and their ranks;
- the unique decomposition of a generic operator into J-even and J-odd parts;
- the vanishing off-diagonal blocks for the even part;
- the vanishing diagonal blocks for the odd part;
- the selection rule on a minimal 1+1 representation.

The generic matrix is only a linear-algebra test fixture; it is **not** a
model of Cartan torsion.

## Epistemic status

- **PROVED (algebraic):** the parity projectors and the even/odd operator
  selection rules for any involution J.
- **EXACT_CERTIFICATE:** the B7 parity dimensions and matrix identities
  checked by the audit script.
- **OPEN:** construction of the discrete coframe and Cartan connection on Q6;
  derivation of a torsion endomorphism K_T; its exchange covariance; and the
  torsionful Bochner–Weitzenböck identity.
