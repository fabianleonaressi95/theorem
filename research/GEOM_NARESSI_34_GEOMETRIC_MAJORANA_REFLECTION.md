# GEOM-NARESSI-34 — BB-31 geometric reflection, Majorana intertwiner, and punctured Spin base

## 1. Result

The two-channel compensator plane admits a canonical reflection over the projective director loop. Its extension to the six-dimensional ambient space can be made orientation-preserving by reflecting one distinguished normal direction. Under an explicit fibre isometry, this is exactly the vector action induced by the logical Majorana operator (X_M=i\gamma_4\gamma_5).

This constructs the **reflection intertwiner at the bundle/fibre-action level**. It does not yet prove that the projected BB-31 connection equals the Majorana connection; that is a separate connection-intertwining condition.

## 2. BB-31 compensator and channel swap

Use the exact BB-31 matrix
\[
M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix},
\qquad M^T=M,\quad M^2=I,\quad\det M=1.
\]
For a unit director (u\in\mathbb R^3), set
\[
c_1(u)=(u,0),\qquad c_2(u)=(0,-Mu),\qquad C(u)=(c_1\ c_2).
\]
Then (C^TC=I_2). The ambient channel swap
\[
Q=\begin{pmatrix}0&-M\\-M&0\end{pmatrix}
\]
satisfies
\[
Q^T=Q,\quad Q^2=I_6,\quad\det Q=-1,\quad Q C=CJ,
\qquad J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
Thus Q induces the desired reflection J on the compensator plane, but Q itself is orientation-reversing and is not an element of SO(6). It cannot by itself be lifted to Spin(6).

## 3. Orientation-preserving completion along the projective line

Restrict first to the projective line (mathbb{RP}^1\subset\mathbb{RP}^2) represented by
\[
u(s)=(\cos\pi s,\sin\pi s,0),\qquad 0\le s\le1.
\]
The fixed vector
\[
n=(e_3,0)\in\mathbb R^3\oplus\mathbb R^3
\]
is a unit normal to the compensator plane for every s: (C(u)^Tn=0). Its reflection is
\[
S_n=I_6-2nn^T.
\]
Define the completed reflection on the ambient space by its orthogonal splitting:
\[
\boxed{\mathcal R(u)=C(u)J C(u)^T+(I_6-C(u)C(u)^T)-2nn^T.}
\]
It acts as J on the compensator plane, as −1 on the normal line \(\mathbb R n\), and as +1 on the remaining three normal directions. Consequently
\[
\mathcal R^T=\mathcal R,\quad
\mathcal R^2=I_6,\quad
\det\mathcal R=(-1)(-1)=+1.
\]
Moreover
\[
\mathcal R(u)C(u)=C(u)J,\qquad \mathcal R(u)n=-n.
\]
Since (C(-u)=-C(u)), the projector (CC^T) and therefore (mathcal R) are unchanged at the seam. This is a well-defined smooth SO(6)-valued reflection over the projective loop. The extra normal reflection is not arbitrary: the distinguished (e_3) direction is fixed by the chosen projective-line plane (u_3=0).

## 4. Explicit intertwiner to the Majorana vector action

Diagonalize the channel swap by
\[
c_+(u)=\frac{c_1(u)+c_2(u)}{\sqrt2},\qquad
c_-(u)=\frac{c_1(u)-c_2(u)}{\sqrt2}.
\]
Then
\[
\mathcal R c_+=+c_+,\qquad
\mathcal R c_-=-c_-,\qquad
\mathcal R n=-n.
\]
In the PR #2013 Majorana convention, conjugation by (X_M=i\gamma_4\gamma_5) induces
\[
\gamma_3\mapsto+\gamma_3,\quad
\gamma_4\mapsto-\gamma_4,\quad
\gamma_5\mapsto-\gamma_5,
\]
and fixes \(\gamma_1,\gamma_2,\gamma_6\). Hence the local fibre isometry
\[
\Phi_u:c_+(u)\mapsto\gamma_3,\quad
c_-(u)\mapsto\gamma_4,\quad
n\mapsto\gamma_5
\]
intertwines the restrictions:
\[
\boxed{\Phi_u\,\mathcal R(u)|_{\mathcal C\oplus\mathbb R n}
=R_{X_M}\,\Phi_u.}
\]
This is an exact geometric realization of the reflection action required by GEOM-NARESSI-29, on the three-dimensional subbundle consisting of the compensator plane plus the selected normal line.

At the spinor level the lift is represented, up to the central sign, by \(\gamma_4\gamma_5\); multiplying by the conventional phase i gives the Hermitian logical involution (X_M=i\gamma_4\gamma_5), with (X_M^2=I). The Spin element itself squares to −I, as expected for a π rotation.

The map Φ is a local-frame bundle isometry with the same seam transition as the projective compensator frame. It is not a proof that a globally fixed, untwisted Majorana frame has been identified with the compensator bundle. The transition/connection matching must be retained.

## 5. Why this is not the BB-31 exchange E

The original BB-31 complex structure
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix}
\]
satisfies (E^2=-I_6), so it is an order-four map. The channel swap Q and its orientation-preserving completion ℛ are involutions. They have different geometric roles:
- E is the quarter-turn/exchange-odd structure;
- Q swaps the two compensator channels but reverses ambient orientation;
- ℛ completes that plane reflection by a normal reflection, yielding an SO(6) involution.

No equality between E and ℛ is asserted.

## 6. Resolving the global Spin obstruction by restricting the base

On the full projective plane,
\[
w_2(L\oplus L)=a^2\ne0,
\]
so the full compensator plane over all of \(\mathbb{RP}^2\) is not Spin. The physical construction above only needs the director loop, or a punctured projective parameter space.

For the projective line \(\mathbb{RP}^1\simeq S^1\),
\[
H^2(\mathbb{RP}^1;\mathbb F_2)=0.
\]
Likewise, \(\mathbb{RP}^2\) with a point removed is homotopy equivalent to a Möbius band and has (H^2(-;\mathbb F_2)=0). Therefore the restricted oriented plane bundle admits Spin structures. The obstruction is not magically cancelled: it disappears because the two-dimensional top cohomology class is no longer present on the punctured base.

This gives a mathematically legitimate domain for the loop/defect construction. It does not prove that the full, unpunctured \(\mathbb{RP}^2\) has a Spin lift.

## 7. Exactness and remaining gap

- **EXACT_CERTIFICATE:** (Q^2=I), δet Q=−1, (QC=CJ); ℛ is symmetric, involutive and determinant +1; ℛ acts by (+1,−1,−1) on (c+,c−,n); the PR #2013 logical reflection has the same vector action on (γ3,γ4,γ5).
- **PROVED:** the reflection intertwiner exists over the chosen projective line at the level of the compensator-plus-normal bundle and the Majorana vector action. Restricting the base to the projective line or punctured projective plane removes the w₂ obstruction to a Spin structure.
- **CONDITIONAL:** the spinor lift is the physical logical X_M only after the Majorana bundle, its seam transition, and the Spin structure are identified with the compensator construction.
- **OPEN:** prove connection intertwining (not just fibre-action intertwining), derive the Wilson transport from BB-31/Q6 data, and establish device-level gap/parity protection and a physical braid protocol.

## 8. Reproducible audit

Run:
- `python scripts/audit_geom_naressi_34_geometric_majorana_reflection.py`
- `python -m unittest tests.test_geom_naressi_34_geometric_majorana_reflection -v`


## 9. Seam transition and the two distinct Spin lifts

The adapted compensator frame on the rank-three bundle is F(s)=(c_+(s),c_-(s),n). Since u(1)=-u(0), its endpoint transition is D_seam=diag(-1,-1,+1). Under the fibre isometry this is the same transition on the Majorana frame (gamma_3,gamma_4,gamma_5). Its Spin lift is gamma_3 gamma_4, whose square is -I; in the PR #2013 logical doublet it restricts to i Z_M. Thus the Mobius seam produces the desired logical holonomy.

The geometric reflection itself has matrix D_refl=diag(+1,-1,-1) on that same three-frame. Its Spin lift is gamma_4 gamma_5, and the logical unitary is X_M=i gamma_4 gamma_5. These are different transformations: D_seam is the loop transition, while D_refl is the reflection symmetry. Their induced logical operators satisfy X_M (i Z_M) X_M^-1=(i Z_M)^-1. This recovers the infinite-dihedral relation of GEOM-NARESSI-29 from the two geometric operations, at the bundle-action level.

The seam transition is in SO(3), and its lift is fixed up to the central sign by the chosen Spin structure/path convention. No global Spin structure on the full RP2 is asserted.


## 10. Connection-level bundle intertwining on RP1

On the universal cover of RP1 use the local orthonormal frame F(s)=(c_+(s),c_-(s),n). Direct differentiation gives F(s)^T dF(s)=0: the c1,c2 diagonal terms are u^T du=0, the channel cross terms vanish, and n is constant. The deck transformation s->s+1 has F(s+1)=F(s)D_seam with D_seam=diag(-1,-1,+1). Thus the descended connection is flat locally, with global vector holonomy D_seam.

Define the rank-three Majorana vector bundle over the same base by local frame G=(gamma_3,gamma_4,gamma_5), the same transition D_seam, and the flat local connection G^T dG=0. The map Phi(F)=G is then a genuine connection-preserving bundle isometry: it matches both local connection matrices (zero) and the seam transition. Its Spin lift has monodromy gamma_3 gamma_4, restricting to i Z_M on the PR #2013 logical doublet.

The reflection has constant matrix D_refl=diag(+1,-1,-1) in both frames. Since D_refl commutes with D_seam, it is a globally defined parallel bundle endomorphism. Its Spin lift is gamma_4 gamma_5, with logical representative X_M=i gamma_4 gamma_5, and it conjugates the seam Spin monodromy to its inverse. Therefore the abstract flat bundle with connection, seam holonomy, and reflection action are intertwined exactly over RP1.

Scope: the target Majorana vector bundle and its connection here are the bundle transported by Phi. This proves an abstract geometric connection model and its exact intertwining. It does not prove that a microscopic BBGN/Q6 Hamiltonian or a device's independently defined Majorana zero-mode bundle produces this connection. That physical derivation remains OPEN.
