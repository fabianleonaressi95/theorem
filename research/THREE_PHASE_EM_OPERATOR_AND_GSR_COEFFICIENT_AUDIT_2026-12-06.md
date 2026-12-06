# Three-phase electromagnetism: exact \(\sqrt3\) operator and coefficient audit

**Date:** 6 December 2026  
**Status:** exact finite-dimensional identities plus explicit unresolved identification gates.  
**Purpose:** determine which parts of the proposed bridge from balanced three-phase electromagnetism to the GSR coefficients are actually derived.

## 1. Balanced three-phase space

Let \(V=\mathbb R^3\) carry the standard Euclidean inner product and let
\[
\mathbf 1=(1,1,1)^T,\qquad
P_0=\frac13\mathbf1\mathbf1^T,\qquad
P_2=I-P_0.
\]
Then
\[
V=\operatorname{span}\{\mathbf1\}\oplus V_{\rm bal},
\qquad
V_{\rm bal}=\{v\in\mathbb R^3:v_1+v_2+v_3=0\},
\]
with \(\operatorname{rank}P_0=1\) and \(\operatorname{rank}P_2=2\).

The balanced condition is the zero-sequence-free condition for a symmetric three-phase phasor system. It is not a statement that every physical electromagnetic configuration has zero common mode.

## 2. Theorem A — line-to-line map and the Vesica factor

Define the cyclic line-difference operator
\[
B=
\begin{pmatrix}
1&-1&0\\
0&1&-1\\
-1&0&1
\end{pmatrix}.
\]
Then
\[
B\mathbf1=0,\qquad
B^TB=3I-\mathbf1\mathbf1^T=3P_2.
\]
Consequently, for every balanced phase vector \(v\in V_{\rm bal}\),
\[
\boxed{\|Bv\|^2=3\|v\|^2,\qquad \|Bv\|=\sqrt3\,\|v\|.}
\]

**Proof.** Direct multiplication gives
\[
B^TB=
\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&2\end{pmatrix}
=3I-J=3P_2,
\]
where \(J=\mathbf1\mathbf1^T\). Since \(P_2v=v\) for balanced \(v\), the norm identity follows. \(\square\)

For balanced sinusoidal phasors, this is the familiar line-to-line/phase-voltage magnitude relation \(V_{LL}=\sqrt3V_{\rm phase}\). Geometrically, it is the same \(\sqrt3\) chord factor as the Vesica/equilateral \(120^\circ\) configuration. The identity is exact and independent of a golden-ratio ansatz.

**Important distinction.** \(B^TB=3P_2\) is the Gram/energy operator of the line-difference map. It is positive semidefinite, has eigenvalues \(0,3,3\), and trace \(6\). It is not the adjacency matrix \(J-I\).

## 3. Theorem B — the \(-2\) trace is a balanced graph trace, not yet an EM energy

Let
\[
A=J-I,\qquad P_2=I-\frac13J.
\]
Since \(JP_2=0\),
\[
AP_2=(J-I)P_2=-P_2,
\]
and hence
\[
\boxed{\operatorname{tr}(AP_2)=-\operatorname{tr}(P_2)=-2.}
\]

This is an exact graph-theoretic trace on the two-dimensional balanced subspace. It can supply the numerical coefficient \(-2\) in a candidate expansion only if the physical electromagnetic interaction operator is shown to be \(A\), with this normalization and this projection.

For comparison, the actual line-difference Gram operator is
\[
B^TB=3P_2,\qquad
\operatorname{tr}(B^TB\,P_2)=6.
\]
Thus the value \(-2\) does not follow from the line-to-line voltage relation alone. A physical derivation of \(-2\) must identify a separate signed mutual-coupling operator or explain a justified subtraction.

## 4. The quadratic response polynomial and its exact data

The polynomial
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
\]
is exactly characterized by
\[
f(0)=\frac12,\qquad
f'(0)=\frac1{120},\qquad
f''(x)=\frac1{120}.
\]
Equivalently, it is the unique quadratic with those Taylor data. In discrete form,
\[
\Delta^2 f=\frac1{120},\qquad
f(0)=\frac12,\qquad
\Delta f(0)=\frac1{80}.
\]
The three interpolation values are
\[
f(0)=\frac12,\qquad f(1)=\frac{41}{80},\qquad f(2)=\frac8{15}.
\]

The coefficient \(1/240\) is therefore algebraically \(\frac12(1/120)\); it is not an independent count. The count of 120 flags can motivate a uniform atomic measure \(\mu(F)=1/120\), but cardinality alone does not prove that the first or second derivative of a physical response equals that measure. The interpretation of \(x\) must be supplied by a physical or geometric observable before \(f\) becomes a response law.

## 5. Conditional bookkeeping for the first two GSR coefficients

Pellis's expression is
\[
P(\varphi)=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5}.
\]
The first two integer coefficients admit the following exact candidate bookkeeping:
\[
360=3\cdot120,
\qquad
-2=\operatorname{tr}\bigl((J-I)P_2\bigr).
\]
The first equality can be read as three phase channels times 120 flag states only after a map between those channel/flag indices and the physical state space is specified. The second equality is a balanced-subspace graph trace only after the physical coupling operator is identified with \(J-I\).

Neither equality alone derives the golden weights \(\varphi^{-2}\) and \(\varphi^{-3}\). The quadratic \(f\) supplies Taylor coefficients \(1/120\) and \(1/240\), but it does not by itself produce \(360\), \(-2\), or the powers of \(\varphi\).

## 6. The fifth-order term remains an independent problem

The remaining term
\[
(3\varphi)^{-5}
\]
contains three distinct pieces requiring derivation:
- the base \(3\varphi\);
- the exponent \(5\);
- the unit coefficient and its normalization.

A fifth temporal harmonic in a three-phase circuit is not automatically a degree-five invariant or representation of \(2I\). The two constructions have different group actions and must not be identified without an explicit intertwiner and a physical observable.

## 7. Required electromagnetic derivation

To promote the candidate coefficient bookkeeping to a derivation, construct the physical operator from a specified field/circuit model:

1. Define the three phase fields or winding currents \(I_a,I_b,I_c\), including their spatial supports and orientations.
2. Derive the self- and mutual-inductance matrix from the field energy (or from the Neumann integral for thin closed circuits):
   \[
   M_{ab}=\frac{\mu_0}{4\pi}
   \oint_{\Gamma_a}\oint_{\Gamma_b}
   \frac{d\ell_a\cdot d\ell_b}{|r_a-r_b|}.
   \]
3. Separate common mode and balanced mode with \(P_0,P_2\), and compute the spectrum and trace of the resulting normalized interaction operator.
4. Establish, rather than assume, whether the balanced operator is proportional to \(J-I\), \(B^TB\), or a different matrix.
5. Define the observable \(x\) entering \(f(x)\), and derive its first and second response coefficients from the field energy or action.
6. Only then test whether the 120 flag measure and the 240 Q6 plaquette structure induce the required normalization.
7. Derive the golden scaling and the fifth-order correction independently; do not insert \(\varphi\) or exponent five as fitted labels.

## 8. Acceptance status

- \(V_{LL}=\sqrt3V_{\rm phase}\) for balanced phasors: **EXACT**.
- \(B^TB=3P_2\): **EXACT**.
- \(\operatorname{tr}((J-I)P_2)=-2\): **EXACT graph identity**.
- \(f(x)=1/2+x/120+x^2/240\) from the stated Taylor data: **EXACT conditional polynomial identity**.
- \(360=3\cdot120\): **EXACT arithmetic; physical indexing interpretation OPEN**.
- \(-2\) as the actual electromagnetic coupling coefficient: **OPEN**.
- \(1/120\) as a physical response derivative from 120 flags: **OPEN**.
- \(1/240\) as a separately counted Q6 face contribution: **NOT ESTABLISHED**; it follows algebraically from the quadratic Taylor condition.
- \((3\varphi)^{-5}\): **OPEN**.
- Derivation of \(\alpha\) from this chain: **OPEN**.

The immediate next theorem is not a numerical fit. It is the derivation of the actual normalized three-phase interaction operator from a specified electromagnetic geometry.
