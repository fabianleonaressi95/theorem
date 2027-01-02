# GEOM-NARESSI-06U — explicit matrices and the Cartan intertwining criterion

## 1. The Fano stabilizer module

Use coordinates (a,b,c) indexed by the three edges (12,13,23) of the
selected Fano line L={1,2,3}. The cohomology module is
\[
M=\mathbb F_2^3,
\qquad
W_2=\{(a,b,c):a+b+c=0\}.
\]
A basis of W_2 is
\[
u=(1,1,0),\qquad v=(1,0,1).
\]

The point transposition (12) fixes edge 12 and swaps edges 13 and 23.
The point transposition (23) fixes edge 23 and swaps edges 12 and 13.
Their matrices in the basis (u,v), with column-vector convention, are
\[
S=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix}
\quad (\mathbb F_2).
\]
Direct multiplication gives
\[
S^2=T^2=I,\qquad (ST)^3=I.
\]
They generate GL(2,2)≅S3. The full line stabilizer S4 acts through
S4→S3 with kernel V4, so V4 acts trivially on W2.

The fixed defect class is d=(1,1,1). The full module splits:
\[
M=\langle d\rangle\oplus W_2.
\]
This is an equivariant splitting, not merely a vector-space splitting:
both summands are preserved by every coordinate permutation.

## 2. Integral and real lift

Let S3 act on Z^3 by permuting the three edge coordinates. This is an
integral lift of the permutation action on M after reduction modulo 2.
Over R, its invariant line is
\[
D=\mathbb R(1,1,1),
\]
and its standard plane is
\[
P=\{(x,y,z)\in\mathbb R^3:x+y+z=0\}.
\]
Thus
\[
\mathbb R^3=D\oplus P.
\]
The action on P is the ordinary two-dimensional reflection representation
of S3. In the real basis
\[
p_1=(1,-1,0),\qquad p_2=(1,1,-2),
\]
the two generators (12) and (23) have matrices
\[
S_{\mathbb R}=
\begin{pmatrix}-1&0\\0&1\end{pmatrix},
\qquad
T_{\mathbb R}=
\begin{pmatrix}\tfrac12&\tfrac32\\[2pt]\tfrac12&-\tfrac12\end{pmatrix}.
\]
They obey the same Coxeter relations S_R²=T_R²=(S_RT_R)³=I.
This gives a characteristic-zero representation with the same abstract
S3 type. It does not identify an F2 vector with a real vector; it is an
integral representation lift followed by reduction/extension of scalars.

## 3. Exact criterion for a Cartan coframe bridge

Let E_C be the real three-dimensional Cartan coframe space and let
\[
\sigma_C:S_4\to GL(E_C)
\]
be the action induced by the actual B7/BGTD transported coframe
(not a guessed sign change).

A valid bridge requires:

1. An invariant line D_C⊂E_C carrying the trivial S4 representation.
2. An invariant plane P_C complementary to D_C.
3. The induced action on P_C factors through S4/V4≅S3 and is
   equivalent over R to the standard two-dimensional S3 representation.
4. An invertible linear map J:P→P_C satisfying
   \[
   J\,\sigma_P(g)=\sigma_C(g)|_{P_C}\,J
   \quad\text{for generators }g=(12),(23).
   \]
5. Compatibility of the distinguished defect line with the transported
   holonomy/coframe direction; this must be checked geometrically, not
   inferred from dimensions.

The matrix equations in item 4 are a finite exact linear system for the
four entries of J once the actual Cartan generator matrices are supplied.
A nonzero invertible solution proves the intertwiner. If the Cartan
action is not a representation of this S3 quotient, the proposed bridge
fails in this form and the group/action must be revised.

## 4. Important exclusion

The earlier local ansatz S(x,y,z)=(x,-y,-z) from GEOM-NARESSI-37 had
a covariance defect and is not used here. Nor do we identify the
Fano two-plane with a Majorana sector or a Q6 logical fibre. The actual
transported Cartan matrices from GEOM-NARESSI-38, including the
vertex/edge/face frame transports, are the required input for the next
exact test.

## Epistemic status

- **PROVED:** explicit F2 matrices, Coxeter relations, S3 quotient action,
  and the split 1+2 module.
- **EXACT_REPRESENTATION_LIFT:** the integral permutation module and its
  real standard-plane representation.
- **OPEN:** numerical/exact Cartan intertwiner J, because the actual
  transported generator matrices from the B7 Cartan coframe lift have
  not yet been imported and audited in this dossier.
- **OPEN:** compatibility with Majorana/Spin^c/Q6.

No CI result is claimed by this mathematical note. The PR remains
open, draft and unmerged.
