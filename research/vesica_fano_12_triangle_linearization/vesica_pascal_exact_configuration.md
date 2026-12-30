# Exact Pascal configuration from the two Vesica circles

**Status: EXACT_CERTIFICATE (rational coordinates and projective incidence).**

## 1. The two circles

Take two unit circles in the affine plane:
\[
C_-:(x+\tfrac12)^2+y^2=1,\qquad
C_+:(x-\tfrac12)^2+y^2=1.
\]
Their centers are separated by one radius, so their common lens is a classical Vesica.

Choose three points on each circle:
\[
\begin{aligned}
P_1&=(-\tfrac{13}{10},-\tfrac35),&
P_2&=(-\tfrac{11}{10},-\tfrac45),&
P_3&=(-\tfrac12,-1),\\
P_4&=(\tfrac12,-1),&
P_5&=(\tfrac{13}{10},-\tfrac35),&
P_6&=(-\tfrac12,0).
\end{aligned}
\]
Direct substitution gives \(P_1,P_2,P_3\in C_-\) and \(P_4,P_5,P_6\in C_+\).

## 2. A common nonsingular conic

All six points satisfy
\[
\mathcal C:4x^2+24y^2+24y-1=0.
\]
Its homogeneous equation is
\[
-4X^2-24Y^2-24YZ+Z^2=0.
\]
The symmetric matrix
\[
\begin{pmatrix}
-4&0&0\\
0&-24&-12\\
0&-12&1
\end{pmatrix}
\]
has determinant \(672\ne0\). Thus \(\mathcal C\) is a nonsingular projective conic.

## 3. Exact Pascal computation

Take the hexagon in the order \(P_1,P_2,P_3,P_4,P_5,P_6\). The three intersections of opposite sides are:
\[
\begin{aligned}
X_1&=(P_1P_2)\cap(P_4P_5)=[13:44:-30],\\
X_2&=(P_2P_3)\cap(P_5P_6)=[3:-1:0],\\
X_3&=(P_3P_4)\cap(P_6P_1)=[11:6:-6].
\end{aligned}
\]
Their determinant is
\[
\det\begin{pmatrix}
13&3&11\\
44&-1&6\\
-30&0&-6
\end{pmatrix}=0.
\]
Equivalently, all three satisfy the Pascal line
\[
\boxed{6X+18Y+29Z=0}.
\]
This is an exact rational-coordinate certificate of Pascal collinearity.

## 4. What this establishes—and what it does not

Established:
- the six points are split three-and-three between the two Vesica circles;
- the six points lie on one explicitly given nonsingular conic;
- the six-point order has an explicitly verified Pascal line.

Not yet established:
- that this particular six-point choice is forced by the user's earlier spherical band/rectangle/square/triangle subdivision;
- that the construction is invariant under the antipodal map of the sphere;
- an incidence-preserving identification of these Pascal data with the \(K_4\) cycle-space model of Fano.

The configuration is a genuine algebraic starting point, not yet the complete Vesica-to-Fano bridge. In particular, do not claim a Fano subplane in \(\mathbb{RP}^2\).


## 5. The Pascal line maps to a Fano line via the six edges of K₄

Label the six points by the six edges of \(K_4\):
\[
P_1\leftrightarrow AB,\quad P_2\leftrightarrow AC,\quad
P_3\leftrightarrow AD,\quad P_4\leftrightarrow CD,\quad
P_5\leftrightarrow BD,\quad P_6\leftrightarrow BC.
\]
This partitions the two circle-triples canonically as the star at \(A\),
\(\{AB,AC,AD\}\), and its complementary triangle,
\(\{BC,BD,CD\}\).

The three Pascal opposite-side pairs use the following four-edge sets:
\[
\begin{aligned}
X_1 &: AB+AC+BD+CD,\\
X_2 &: AC+AD+BC+BD,\\
X_3 &: AD+CD+BC+AB.
\end{aligned}
\]
Each is a Hamiltonian 4-cycle in \(K_4\). In the previously fixed cycle-space basis
\[
b_1=AB+AC+BC,\quad b_2=AB+AD+BD,\quad b_3=AC+AD+CD,
\]
their coordinates are
\[
[X_1]=(0,1,1),\quad [X_2]=(1,1,0),\quad [X_3]=(1,0,1).
\]
Thus they are precisely Fano points \(p_6,p_3,p_5\), and
\[
(0,1,1)+(1,1,0)+(1,0,1)=(0,0,0).
\]
They form the Fano line \(356\).

This gives an exact incidence dictionary for this Pascal configuration:
- the three collinear Pascal intersection points \(X_1,X_2,X_3\) are labelled by the three Hamiltonian cycles of \(K_4\);
- those three cycles are the three Fano points on line \(356\).

**Scope:** this identifies one Pascal line with one Fano line through an explicit edge/cycle correspondence. It is not yet a global isomorphism between the real projective configuration and \(PG(2,\mathbb F_2)\), and does not embed Fano in \(\mathbb{RP}^2\). Extending the dictionary to all seven Fano lines and deriving the required Pappus/Desargues configurations remain open.
