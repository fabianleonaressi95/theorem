# Proper projective simultaneous resolution of the compactified A1 quadric family

## Status and scope

This note proves a compact, proper version of the affine simultaneous-resolution construction. The result is a theorem about a projective quadric degeneration after the quadratic base change. It does not identify this family with Q6, a Bergman fan, or an AHK Chow ring.

## The family

Let the base be (B=\mathbb A^1_t), and let
\[
\mathcal Q=\left\{([x:y:z:w],t)\in\mathbb P^3\times B:
x^2+yz=t^2w^2\right\}.
\]
Write
\[
A([x:y:z:w],t)=
\begin{pmatrix}tw+x&y\\z&tw-x\end{pmatrix}.
\]
The equation of \(\mathcal Q\) is \(\det A=0\). Define the incidence variety
\[
\widetilde{\mathcal Q}=
\left\{(P,t,[u:v])\in\mathbb P^3\times B\times\mathbb P^1:
(tw+x)u+yv=0,\quad zu+(tw-x)v=0\right\}.
\]
Let \(\pi:\widetilde{\mathcal Q}\to\mathcal Q\) forget \([u:v]\), and let
\(f:\widetilde{\mathcal Q}\to B\) be projection to \(t\).

## Theorem

The morphism \(f\) is smooth and proper. Its fibers have the following descriptions:

1. For \(t\ne0\), \(\pi_t\) is an isomorphism and
   \(\widetilde{\mathcal Q}_t=\mathcal Q_t\) is a smooth quadric surface,
   hence isomorphic over \(\mathbb C\) to \(\mathbb P^1\times\mathbb P^1\).
2. The central fiber \(\widetilde{\mathcal Q}_0\) is the minimal resolution of the projective quadric cone
   \(x^2+yz=0\). It is the Hirzebruch surface
   \(\mathbb F_2=\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(-2))\).
   Its exceptional section \(E\) satisfies \(E^2=-2\).
3. The family is a smooth proper projective morphism. In particular, by Ehresmann's theorem all fibers are mutually diffeomorphic. Each fiber is projective and Kähler, and the incidence embedding supplies a relative ample line bundle.

### Proof

**(a) The incidence map resolves exactly the vertex.**
The matrix \(A\) has determinant zero on \(\mathcal Q\), so its rank is at most one. If it is nonzero, its kernel is a unique point of \(\mathbb P^1\), and the incidence equations select exactly that point. The matrix vanishes precisely when
\[
t=0,\qquad [x:y:z:w]=[0:0:0:1].
\]
Thus \(\pi\) is an isomorphism away from the vertex and its fiber over the vertex is \(\mathbb P^1\). Since \(\widetilde{\mathcal Q}\) is closed in
\(\mathcal Q\times\mathbb P^1\), the map \(\pi\) is projective, hence proper.

**(b) Smoothness and the submersion property.**
Away from the vertex, \(\pi\) is an isomorphism. The total hypersurface \(\mathcal Q\) is smooth away from that vertex: the derivatives of
\(x^2+yz-t^2w^2\) with respect to \((x,y,z,w,t)\) can vanish on the projective hypersurface only at
\((P,t)=([0:0:0:1],0)\).

The submersion assertion away from the vertex is also direct: at every point other than the vertex, the derivatives in the projective coordinates \((x,y,z,w)\) are not all zero. Indeed, their simultaneous vanishing forces \(x=y=z=0\) and \(t^2w=0\), which on \(\mathcal Q\) leaves only the vertex. Thus the fiber equation has a nonzero differential in a fiber direction, and the projection to \(t\) is a submersion there.\n\nIt remains to check the incidence variety near the exceptional locus. Work in the affine chart \(w=1\). On \(u=1\), put \(v=q\). The incidence equations solve as
\[
x=-t-yq,\qquad z=-2tq-yq^2,
\]
so \((t,y,q)\) are smooth coordinates and \(f\) is the coordinate projection to \(t\). On \(v=1\), put \(u=q\); the equations solve as
\[
x=t+zq,\qquad y=-2tq-zq^2,
\]
so \((t,z,q)\) are smooth coordinates and again \(f\) is a submersion. These charts cover the exceptional \(\mathbb P^1\). Consequently \(\widetilde{\mathcal Q}\) is smooth and \(f\) is a holomorphic submersion everywhere.

**(c) Properness of the family.**
The variety \(\widetilde{\mathcal Q}\) is closed in
\(\mathbb P^3\times\mathbb A^1\times\mathbb P^1\). The projection
\(\mathbb P^3\times\mathbb A^1\times\mathbb P^1\to\mathbb A^1\)
is projective, and therefore proper; its restriction to a closed subvariety is proper. Thus \(f\) is proper. This is the key distinction from the affine family, whose fibers are noncompact and whose map to the affine parameter line is not proper.

**(d) The fibers.**
For \(t\ne0\), the matrix cannot vanish at a projective point: its vanishing would force \(x=y=z=0\) and \(tw=0\), impossible when \(t\ne0\). Hence the kernel line is unique everywhere, so \(\pi_t\) is an isomorphism. The quadric is smooth because its projective gradient cannot vanish at a point of the quadric when \(t\ne0\). A smooth quadric surface over \(\mathbb C\) is \(\mathbb P^1\times\mathbb P^1\).

For \(t=0\), the incidence construction is the standard resolution of the rank-one quadric cone. Its ruling parameter is \([u:v]\); the two affine charts above, with \(t=0\), have transition
\[
z=-yq^2,\qquad q'=q^{-1},\qquad y'=-yq^2.
\]
This is the transition of the line bundle \(\mathcal O_{\mathbb P^1}(-2)\) along the exceptional zero section. The projective completion is
\(\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(-2))=\mathbb F_2\).
The exceptional section is the negative section, with self-intersection \(-2\); there are no exceptional curves of self-intersection \(-1\), so this is the minimal resolution.

**(e) Relative projectivity and Kählerness.**
The incidence variety is closed in
\(\mathbb P^3\times\mathbb A^1\times\mathbb P^1\), so \(f\) is projective. The restriction of
\(\mathcal O_{\mathbb P^3}(1)\boxtimes\mathcal O_{\mathbb P^1}(1)\)
is relatively ample (the ambient product polarization is relatively ample over \(\mathbb A^1\)). Its curvature gives a relative Kähler form on the smooth fibers. Since \(f\) is a proper holomorphic submersion, Ehresmann's theorem applies and all fibers are diffeomorphic. In particular the central \(\mathbb F_2\) and a smooth quadric \(\mathbb P^1\times\mathbb P^1\) have the same underlying differentiable four-manifold.

This completes the proof. \(\square\)


## Relative polarization and transport of the exceptional class

Let
\[
\mathscr L=
\left(\mathcal O_{\mathbb P^3}(1)\boxtimes
\mathcal O_{\mathbb P^1}(1)\right)
\big|_{\widetilde{\mathcal Q}}.
\]
This is relatively ample over \(B\), since it is the restriction of the Segre polarization on the projective factor
\(\mathbb P^3\times\mathbb P^1\) in the ambient product over \(B\).

On the central fiber \(F_2\), let \(E\) denote the negative section and let \(f_0\) denote a fiber of the ruling
\(r:F_2\to\mathbb P^1_{[u:v]}\). Then
\[
E^2=-2,\qquad E\cdot f_0=1,\qquad f_0^2=0.
\]
The morphism to the quadric cone contracts \(E\), and the pullback of a hyperplane of the cone has class
\[
H=E+2f_0.
\]
The incidence projection \(r\) contributes the class \(f_0\), so
\[
c_1(\mathscr L|_{F_2})=H+f_0=E+3f_0,
\qquad
\mathscr L\cdot E=1,
\qquad
\mathscr L^2=4.
\]
In particular, the relative ample polarization is **not** the contraction polarization \(H\): the extra incidence factor gives strictly positive degree on the exceptional curve.

For a noncentral fiber, write \(A,B\) for the two ruling classes on
\(\mathbb P^1\times\mathbb P^1\), normalized by
\[
A^2=B^2=0,\qquad A\cdot B=1.
\]
The hyperplane class is \(A+B\), and the incidence projection selects one ruling; choose labels so that its pullback of \(\mathcal O_{\mathbb P^1}(1)\) has divisor class \(A\). Thus
\[
c_1(\mathscr L|_{\mathcal Q_t})=2A+B,
\qquad
(2A+B)^2=4.
\]

Because \(f\) is a proper smooth submersion over the contractible base \(\mathbb A^1(\mathbb C)\), Ehresmann's theorem identifies the integral cohomology lattices of the fibers (noncanonically, after choosing a trivialization). Under an identification compatible with the ruling class \(f_0\leftrightarrow A\) and the hyperplane class \(H\leftrightarrow A+B\), the exceptional class transports as
\[
[E]\longleftrightarrow [B-A].
\]
Indeed, \((B-A)^2=-2\), \((B-A)\cdot A=1\), and
\((2A+B)\cdot(B-A)=1\), matching the central intersection data and the degree of the relative polarization. The class is therefore a root of square \(-2\) in the smooth-quadric lattice, represented as the **difference of the two rulings**. This statement concerns the topological local system and intersection pairing; it does not assert that this class is effective or represented by a holomorphic curve on a generic fiber.

### Polarization/exceptional-class corollary

The compact simultaneous resolution carries a relative ample class whose restriction has square four on every fiber. On the central fiber it is \(E+3f_0\); on a smooth fiber it is \(2A+B\). The central exceptional class \(E\) is transported, up to the choice of ruling labels and the Ehresmann identification, to the root class \(B-A\). The contraction class \(H=E+2f_0\), by contrast, has zero intersection with \(E\) and is not relatively ample on the resolved central fiber.

## Picard–Lefschetz monodromy and the quadratic base change

Let
\[
\mathcal Q_\mu=\{([x:y:z:w],\mu)\in\mathbb P^3\times\mathbb A^1_\mu:
x^2+yz=\mu w^2\},
\]
and restrict the projection to a sufficiently small punctured disk
\(0<|\mu|<\varepsilon\). A smooth fiber is a quadric surface
\(Q_\mu\simeq\mathbb P^1\times\mathbb P^1\). Write \(A,B\in
H_2(Q_\mu,\mathbb Z)\) for the two ruling classes, with
\[
A^2=B^2=0,\qquad A\cdot B=1.
\]
The vanishing class is, up to sign,
\[
\delta=B-A,\qquad \delta^2=-2.
\]

### Theorem (A1 Picard–Lefschetz reflection)

The geometric monodromy around a positively oriented simple loop about
\(\mu=0\) acts on \(H_2(Q_\mu,\mathbb Z)\) by
\[
T(\gamma)=\gamma+(\gamma\cdot\delta)\delta.
\]
In particular,
\[
T(A)=B,\qquad T(B)=A,\qquad T(\delta)=-\delta,
\]
and \(T^2=\mathrm{id}\).

**Proof.** The singularity of the central fiber at
\([0:0:0:1]\) has local equation \(x^2+yz=0\), an ordinary double
point of complex dimension two (the A1 surface singularity). Its
smoothing has Milnor number one and a single vanishing 2-sphere.
The middle-dimensional intersection form on that vanishing sphere is
\(-2\). The Picard–Lefschetz formula in complex dimension two is
\(T(\gamma)=\gamma+(\gamma\cdot\delta)\delta\). The simultaneous
resolution calculation above identifies the transported exceptional
root with \(B-A\); this is precisely the vanishing root, up to its
irrelevant sign. Substitution gives
\[
A\cdot\delta=1,\qquad B\cdot\delta=-1,
\]
hence \(T(A)=B\) and \(T(B)=A\). Applying the formula twice gives
\(T^2=1\). \(\square\)

### Corollary (effect of the Weyl double cover)

Under the base change \(\mu=t^2\), a loop once around \(t=0\)
projects to a loop twice around \(\mu=0\). Therefore the monodromy
of the pulled-back smooth family around \(t=0\) is
\[
T_t=T_\mu^2=\mathrm{id}.
\]
Thus the quadratic base change kills the A1 Picard–Lefschetz
monodromy. The Weyl group is \(W(A_1)\simeq\mathbb Z/2\), acting
on the root lattice \(\mathbb Z\delta\) by \(\delta\mapsto-\delta\).

### Deck transformation is not the same operation as monodromy

The deck involution \(t\mapsto-t\) must not be identified without
qualification with parallel transport around a loop in the \(\mu\)-plane.
They are different constructions: the latter is the Picard–Lefschetz
operator just computed; the former compares two points of the
base-changed parameter line.

For this particular incidence model there is an explicit lift of the
deck involution:
\[
(t,[x:y:z:w],[u:v])
\longmapsto
(-t,[x:-z:-y:w],[v:u]).
\]
Indeed, if
\[
A_t=\begin{pmatrix}tw+x&y\\z&tw-x\end{pmatrix},
\qquad
P=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]
then the transformed matrix is \(-P A_t P\), so its kernel is
\(P(\ker A_t)\), exactly as prescribed by \([u:v]\mapsto[v:u]\).
This lift preserves the incidence ruling as a fibration (it acts on
its base \(\mathbb P^1\)); it is not the Picard–Lefschetz reflection
that exchanges the two ruling classes. Consequently the Weyl
reflection statement belongs to monodromy over the punctured
\(\mu\)-disk, while triviality after \(\mu=t^2\) is the
monodromy statement for the pulled-back family. No claim is made
that the deck involution itself acts as \(T\) on the cohomology of
a fixed fiber.

### Scope

This computation is integral and concerns \(H_2\) of the compact
smooth quadric fibers. It does not assert that the generic fiber
contains an effective holomorphic curve in class \(\delta\);
\(\delta\) is the vanishing homology class. It also does not
identify this A1 root with a Q6 cycle, a Bergman matroid root, or
an AHK Chow class.


## Consequences and limits

- Properness is established for the resolved projective family, not for the original affine family.
- Ehresmann gives differentiable local triviality, not a holomorphic trivialization.
- The exceptional class transports to the root \(B-A\) under a chosen marking; Picard–Lefschetz monodromy exchanges the two ruling classes, and the quadratic base change kills that monodromy.
- No identification with Q6, Bergman geometry, or the AHK Chow ring is claimed.
