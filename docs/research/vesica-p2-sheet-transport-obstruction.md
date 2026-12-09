# Vesica P2: D3 selection obstruction and two-sheet transport test

**Status:** exact finite-dimensional representation and matrix audit. The proposed transport form is a geometric candidate, not a physical hinge law.

## 1. D3 obstruction

Use P2 nodal ordering (vertices, then edge midpoints) \((v_1,v_2,v_3,e_{12},e_{23},e_{31})\). Bases for the exact generalized eigenspaces of \(K_0u=\mu M_0u\) are
\[
E_{1/2}=\operatorname{span}\{(-4,0,4,-1,1,0),(0,-4,4,-1,0,1)\},
\]
\[
E_3=\operatorname{span}\{(1,0,-1,-1,1,0),(0,1,-1,-1,0,1)\}.
\]
The 120-degree cycle and a vertex reflection act on both spaces by
\[
R(C)=\begin{pmatrix}-1&-1\\1&0\end{pmatrix},\qquad
R(S)=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Both therefore carry the same standard irreducible two-dimensional \(D_3\) representation, with character \((2,-1,0)\) on identity, rotation and reflection. D3 symmetry determines the representation type but not a canonical direction in the multiplicity space distinguishing these two equivalent copies. A selector needs additional geometric data; it cannot be justified by the target spectrum.

## 2. Two-sheet transport candidate

Define the midpoint-affinity defect
\[
Du=(u_{e_{12}}-(u_{v_1}+u_{v_2})/2,\ 
u_{e_{23}}-(u_{v_2}+u_{v_3})/2,\ 
u_{e_{31}}-(u_{v_3}+u_{v_1})/2)^T.
\]
For two sheets set
\[
B_T((u_+,u_-),(v_+,v_-))=(Du_+-Du_-)^T(Dv_+-Dv_-).
\]
This is symmetric positive semidefinite and couples the two sheets through their P2 midpoint defects. It is not asserted to be the mechanical Jitterbug hinge law.

With unit coefficient and baseline stiffness on each sheet, the even sector retains
\[
p_+(\mu)=\mu(\mu-\tfrac12)^2(\mu-2)(\mu-3)^2.
\]
The odd sector has exact polynomial
\[
p_-(\mu)=\mu(\mu-\tfrac52)(\mu^2-\tfrac{61}{16}\mu+\tfrac{27}{16})^2.
\]
Thus the even sector still contains \(\mu=1/2\): this natural first transport candidate does not remove level 1 and does not derive the reduced \(\{0,4,6\}\) spectrum.

## 3. Epistemic status

- **EXACT:** eigenspace bases, D3 representation matrices and characters, bilinear form, even/odd characteristic polynomials.
- **OPEN:** canonical physical hinge/anti-twin transport; an independent constraint excluding level 1; derivation of the reduced \(\{0,4,6\}\) spectrum.
- No physical validation or derivation of the Liouville coefficients is claimed.

Reproduce with:
~~~bash
python scripts/audit_vesica_p2_sheet_transport_obstruction.py
python -m pytest -q tests/test_vesica_p2_sheet_transport_obstruction.py
~~~
