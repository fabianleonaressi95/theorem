# Simultaneous small resolution of the \(A_1\) smoothing after quadratic base change

**Status:** explicit theorem for the affine family. After the base change \(\mu=t^2\), the total space admits a smooth small resolution whose projection to the \(t\)-line is a holomorphic submersion. The central fiber is the minimal resolution \(\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-2))\); every noncentral fiber is unchanged. The total space is quasi-projective and Kähler. The family over the affine line is not proper.

## 1. The base-changed family as a determinantal hypersurface

Start with
\[
X_\mu=\{(x,y,z)\in\mathbb C^3:x^2+yz=\mu\}.
\]
Make the quadratic base change \(\mu=t^2\), and define
\[
\mathcal X'=
\{(x,y,z,t)\in\mathbb C^3\times\mathbb A^1:
x^2+yz=t^2\}.
\]
Associate the matrix
\[
M(x,y,z,t)=
\begin{pmatrix}
t+x&y\\
z&t-x
\end{pmatrix}.
\]
Then \(\det M=t^2-x^2-yz\), so \(\mathcal X'\) is exactly the rank-at-most-one locus \(\det M=0\).

## 2. Incidence construction

Define
\[
\widetilde{\mathcal X}'=
\left\{(x,y,z,t,[u:v])\in
\mathcal X'\times\mathbb P^1:
(t+x)u+yv=0,\quad zu+(t-x)v=0
\right\}.
\]
Let
\[
\rho:\widetilde{\mathcal X}'\longrightarrow\mathcal X'
\]
forget \([u:v]\), and let \(p:\widetilde{\mathcal X}'\to\mathbb A^1_t\) be the projection to \(t\).

For every nonzero rank-one matrix \(M\), its kernel is a unique point of \(\mathbb P^1\). The only rank-zero matrix is \(M=0\), corresponding to \(x=y=z=t=0\), whose inverse image under \(\rho\) is the full \(\mathbb P^1\). Thus \(\rho\) is birational and is an isomorphism away from the origin. It is proper because \(\widetilde{\mathcal X}'\) is closed in \(\mathcal X'\times\mathbb P^1\) and \(\mathbb P^1\) is proper.

## 3. Smoothness and submersion: explicit charts

On the chart \(u=1,\ v=w\), the incidence equations solve as
\[
x=-t-yw,\qquad z=-2tw-yw^2.
\]
Hence this chart has free coordinates \((t,y,w)\), and \(p\) is the coordinate projection \((t,y,w)\mapsto t\).

On the chart \(v=1,\ u=w\), they solve as
\[
x=t+zw,\qquad y=-2tw-zw^2.
\]
This chart has free coordinates \((t,z,w)\), and again \(p\) is the coordinate projection.

These two charts cover \(\widetilde{\mathcal X}'\). Therefore \(\widetilde{\mathcal X}'\) is smooth and
\[
dp\ne0\quad\text{everywhere}.
\]
In particular, \(p\) is a holomorphic submersion and all its fibers are smooth complex surfaces.

## 4. Identification of the fibers

### 4.1 Noncentral fibers

If \(t\ne0\), the matrix \(M\) cannot be zero. Since it has rank one, its kernel is unique. Thus \(\rho\) is an isomorphism over every fiber \(t\ne0\), and
\[
p^{-1}(t)\cong
\{x^2+yz=t^2\}=X_{t^2}.
\]
No modification is made to the smooth affine quadric fibers.

### 4.2 Central fiber

At \(t=0\), the incidence equations become
\[
xu+yv=0,\qquad zu-xv=0.
\]
The induced map
\[
p^{-1}(0)\longrightarrow X_0=\{x^2+yz=0\}
\]
is an isomorphism away from the origin and has exceptional locus \(\mathbb P^1\).

On the first chart the central fiber is parametrized by \((y,w)\), with
\[
x=-yw,\qquad z=-yw^2.
\]
On the second chart it is parametrized by \((z,w)\), with
\[
x=zw,\qquad y=-zw^2.
\]
The transition is the standard transition for the total space of \(\mathcal O_{\mathbb P^1}(-2)\). Equivalently, the exceptional zero section has normal bundle \(\mathcal O_{\mathbb P^1}(-2)\). Hence
\[
p^{-1}(0)\cong
\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-2)),
\qquad E^2=-2.
\]
It is the minimal resolution of the central \(A_1\) fiber.

## 5. Kähler structure on the resolved total space and relative fibers

The incidence variety is the standard small resolution of the three-dimensional ordinary double point. Its projection to \(\mathbb P^1\) identifies it with the total space of
\[
\mathcal O_{\mathbb P^1}(-1)\oplus
\mathcal O_{\mathbb P^1}(-1).
\]
It is therefore the complement of the infinity divisor in the projective bundle
\[
\mathbb P_{\mathbb P^1}
\bigl(\mathcal O\oplus\mathcal O(-1)\oplus\mathcal O(-1)\bigr),
\]
which is projective. Restricting the curvature of an ample line bundle on this projective bundle gives a closed positive \((1,1)\)-form \(\Omega\) on \(\widetilde{\mathcal X}'\). Thus the resolved total space is quasi-projective and Kähler.

Since \(\Omega\) is positive on the whole total space, its restriction to each fiber is a Kähler form. In particular, it supplies a relative Kähler form for the submersion \(p\). On the central fiber this gives a Kähler form on the \((-2)\)-curve resolution, and on noncentral fibers it gives Kähler forms on the affine quadrics.

## 6. Properness: exact statement

The resolution morphism
\[
\rho:\widetilde{\mathcal X}'\to\mathcal X'
\]
is proper and is small (its exceptional locus is one curve, of complex codimension two in the smooth threefold). The family map
\[
p:\widetilde{\mathcal X}'\to\mathbb A^1
\]
is a smooth holomorphic submersion but is **not proper**, because its fibers are noncompact affine/quasi-projective surfaces. No compactness or Ehresmann local-triviality conclusion is asserted.

Thus this is a simultaneous resolution in the relative birational sense for the stated noncompact affine family, not a proper smooth family of compact surfaces.

## 7. Why the quadratic base change is natural

The original smoothing parameter is \(\mu\), while the simultaneous-resolution construction uses \(t\) with \(\mu=t^2\). The map \(t\mapsto\mu=t^2\) is the degree-two Weyl cover for type \(A_1\): the nontrivial Weyl group acts by \(t\mapsto-t\). The base change removes the monodromy obstruction to choosing one of the two small resolutions consistently. The two choices are related by the two rulings of the determinantal quadric and are exchanged by the Weyl involution.

## 8. Conclusions and non-conclusions

**Proved by the explicit incidence charts:**
1. After \(\mu=t^2\), the total space has a smooth small resolution.
2. The projection to the \(t\)-line is a holomorphic submersion.
3. Its central fiber is the minimal \(A_1\) resolution with exceptional self-intersection \(-2\).
4. Its noncentral fibers are the original smooth affine quadrics.
5. The resolved total space is quasi-projective Kähler, and the fibers inherit Kähler forms.

**Not proved here:**
- properness of the family over the affine parameter line;
- compactification with smooth projective fibers and a relative ample class;
- any identification of this family with Q6, the type-\(A_5\) Bergman domain, or the AHK signed degree current.

## 9. Proof dependency

The determinantal equation gives the incidence model. The two explicit affine charts prove smoothness and the submersion property without relying on a general simultaneous-resolution theorem. The rank-one kernel argument proves that the modification is an isomorphism off the origin and that its exceptional fiber is \(\mathbb P^1\). The central chart transition identifies its normal bundle as \(\mathcal O(-2)\). The projective-bundle compactification supplies the Kähler form by restriction of an ample curvature form.
