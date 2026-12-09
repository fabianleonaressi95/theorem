# T160 — Euclidean naturality of the Vesica–Eisenstein frame

**Status:** exact Euclidean construction and exact representation certificate. The frame is derived from ordered centres and the orientation of the plane; it is not inserted as an arbitrary lattice basis.

## 1. Geometric data

Let two unit circles have ordered centres \(O=(0,0)\), \(A=(1,0)\). Their intersections solve
\[
x^2+y^2=1,\qquad (x-1)^2+y^2=1,
\]
hence
\[
P=\left(\frac12,\frac{\sqrt3}{2}\right),\qquad
Q=\left(\frac12,-\frac{\sqrt3}{2}\right).
\]
Choose the positive orientation of the plane. The determinant test
\[
\det(A-O,P-O)=\frac{\sqrt3}{2}>0,\qquad
\det(A-O,Q-O)=-\frac{\sqrt3}{2}<0
\]
selects \(P\) as the positive-side intersection and \(Q\) as the negative-side intersection.

## 2. Frame derived from the Vesica

Define the ordered geometric vectors
\[
e_1=A-O,\qquad e_2=Q-A.
\]
Both are unit vectors and
\[
e_1\cdot e_2=-\frac12,\qquad
\det(e_1,e_2)=-\frac{\sqrt3}{2}.
\]
The remaining radius vector is
\[
A\!P=P-A=-e_1-e_2.
\]
Consequently the map
\[
\boxed{\rho(1)=e_1,\qquad \rho(\omega)=-e_1-e_2=A\!P}
\]
is not a free choice: it is determined by the ordered centre segment, the two intersections, and the plane orientation. Its Gram matrix is
\[
H=\begin{pmatrix}1&-\frac12\\-\frac12&1\end{pmatrix},
\]
and the chord is recovered as
\[
P-Q=e_1+2\rho(\omega),\qquad |P-Q|^2=3.
\]
Thus the same geometric data determine the unit Eisenstein metric and the norm-three chord relation.

## 3. \(C_6\) action and Euclidean covariance

Put \(\zeta_6=1+\omega\). In the ordered rational basis \((1,\omega)\), multiplication by \(\zeta_6\) is
\[
A_6=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\]
Direct exact identities give
\[
A_6^6=I,\qquad A_6^3=-I,\qquad A_6^T H A_6=H.
\]
Under \(\rho\), this action is the physical rotation by \(60^\circ\). For any orientation-preserving Euclidean rotation \(R\), the construction is covariant:
\[
\rho_{R(O),R(A)}=R\circ\rho_{O,A}.
\]
Translations cancel from all displacement vectors and positive scalings multiply both sides by the same scale. The frame is therefore natural under orientation-preserving Euclidean similarities.

## 4. Exact ambiguity classification

The orientation-preserving norm-one units of \(\mathbb Z[\omega]\) are
\[
\{\pm1,\pm\omega,\pm\omega^2\}\cong C_6.
\]
They act by the six rotations of the hexagonal frame. Complex conjugation is represented by
\[
C=\begin{pmatrix}1&-1\\0&-1\end{pmatrix},
\qquad C^2=I,\qquad CA_6C=A_6^{-1}.
\]
Adjoining this reflection gives the full norm-preserving automorphism group
\[
\operatorname{Aut}(\mathbb Z[\omega],N)\cong D_6,\qquad |D_6|=12.
\]

The distinction between the data regimes is:
- **Ordered centres + oriented plane:** the construction fixes one frame; no residual sign or reflection choice remains.
- **Ordered centres, orientation forgotten:** two conjugate frames remain, exchanged by reflection.
- **Unmarked hexagonal lattice:** all twelve \(D_6\) frame symmetries are allowed.

This is the precise sense in which the frame is geometrically natural but its unmarked automorphism group is dihedral. A choice of orientation is essential; it is not an extra algebraic basis choice.

## 5. Relation to T159 and scope

T159 identifies the quotient by the Vesica chord ideal with the order-three K7 discriminant glue subgroup. T160 supplies the missing geometric frame-selection theorem used to interpret the Eisenstein coordinates in that construction.

Together they establish:
1. the Vesica selects the oriented Eisenstein frame;
2. the chord is \(1+2\omega\), of norm \(3\);
3. its ideal quotient is \(\mathbb F_3\);
4. the quotient maps to the K7 order-three glue subgroup.

They do **not** establish an isometry of the full rank-two Eisenstein metric lattice with the full rank-six K7 trace lattice, nor a continuum or physical dynamical law.

## 6. Reproduction

\`\`\`bash
python audits/vesica_frame_naturality.py
python -m pytest -q tests/test_vesica_frame_naturality.py
\`\`\`
