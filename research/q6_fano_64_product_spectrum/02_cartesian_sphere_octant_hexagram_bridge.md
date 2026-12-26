# Cartesian coordinates, spherical sections, octants, and the 64 hexagrams

**Companion note for PR #1966.** This restores the Cartesian/spherical-octant part of the Q6–Fano–Singer program developed in PR #1965. The coordinate correspondences and section criteria are exact; the proposed equivariant identification of spherical geometry with finite projective incidence remains an open construction.

## 1. Cartesian coordinates and the eight octants

Use the standard Cartesian frame (x,y,z) in R^3. The eight open octants are
\[
\mathcal Q_\epsilon=\{(x,y,z):\epsilon_1x>0,\ \epsilon_2y>0,\ \epsilon_3z>0\},
\qquad \epsilon\in\{\pm1\}^3.
\]
Their intersections with the unit sphere are the eight open spherical octants
\[
\mathcal O_\epsilon=\mathcal Q_\epsilon\cap S^2.
\]
Coordinate planes are their boundaries.

A trigram t=(b_1,b_2,b_3) in F_2^3 labels one octant by
\[
\epsilon(t)=((-1)^{b_1},(-1)^{b_2},(-1)^{b_3}).
\]
The eight sign vectors are also the eight vertices of the Cartesian cube [-1,1]^3. Normalizing them gives the eight points epsilon/sqrt(3) on S^2, the vertices of an inscribed cube. These points represent octant labels; they are not the octants themselves.

“Cartesian” here means the coordinate frame and sign decomposition. It must not be confused with Desargues' projective theorem. Descartes' coordinate method supplies a real-coordinate realization; Desargues and Pappus concern incidence geometry.

## 2. A hexagram is a pair of octants, or one orthant in six dimensions

Write a six-line hexagram as
\[
h=(b_1,\ldots,b_6)=(t_-,t_+),\quad
t_-=(b_1,b_2,b_3),\quad t_+=(b_4,b_5,b_6).
\]
Then
\[
F_2^6=F_2^3\times F_2^3,
\]
and its Cartesian sign representative is
\[
\rho(h)=((-1)^{b_1},\ldots,(-1)^{b_6})\in\{\pm1\}^6.
\]
Thus the 64 hexagrams are in bijection with the 64 orthants of R^6, and equivalently with the 64 ordered pairs of three-dimensional octants:
\[
h\longleftrightarrow
(\mathcal O_{\epsilon(t_-)},\mathcal O_{\epsilon(t_+)}).
\]
This is the precise six-dimensional Cartesian lift. A single point of S^2 carries only one trigram; the full hexagram requires the ordered pair or an explicitly defined six-dimensional realization.

The zero trigram is one of the eight sign labels under the bit/sign bijection, but it is not one of the seven projective points of PG(2,2). The seven nonzero trigrams label the seven Fano points.

## 3. All planes cutting a sphere

For the sphere of radius R centered at the origin, write a plane as
\[
\Pi(n,c)=\{x\in R^3:n\cdot x=c\},\qquad \|n\|=1.
\]
It is secant exactly when |c|<R, tangent when |c|=R, and disjoint when |c|>R. Its spherical section is
\[
C(n,c)=\{x\in S_R^2:n\cdot x=c\}.
\]
The parameterization has the equivalence
\[
(n,c)\sim(-n,-c),
\]
because these describe the same unoriented plane. Great circles are the central case c=0, parameterized by unoriented normals, hence by RP^2.

The family of all secant planes has two parameters for the normal direction and one for the offset. The continuum of sections is not a finite set of octants; the octants are a finite partition through which each section can be measured.

## 4. Two secant planes and their common chord

For two unit normals n_1,n_2, put d=n_1 dot n_2. If the planes are not parallel (|d|<1), their common line intersects the sphere S_R^2 precisely when
\[
c_1^2-2dc_1c_2+c_2^2\le R^2(1-d^2).
\]
Strict inequality gives two common points on the sphere; equality gives tangency; violation gives no common point. This is an exact criterion for comparing two spherical sections, rather than treating projected crossings as genuine spatial intersections. Parallel normals are handled separately.

## 5. Exact octant count for a generic secant plane

Take R=1, n in S^2 with all n_i nonzero, and 0<c<1. Count an octant only if the circle C(n,c) has a two-dimensional relative interior in that spherical octant; a contact only on a coordinate plane or axis is not counted.

By changing coordinate signs, assume a_i=|n_i|>0. Put p_i=n_i^2, so p_1+p_2+p_3=1. For each nonempty proper subset A of {1,2,3}, the corresponding mixed-sign octant is crossed with interior exactly when
\[
c^2<\sum_{i\in A}p_i.
\]
The fully aligned octant is crossed with interior exactly when c<1 and c>min_i a_i; the fully opposed octant is not crossed for c>0. Therefore
\[
\boxed{
N(n,c)=
\sum_{\varnothing\ne A\subsetneq\{1,2,3\}}
\mathbf1\!\left(c^2<\sum_{i\in A}n_i^2\right)
+\mathbf1\!\left(c>\min_i|n_i|\right).
}
\]
In particular N(n,c)<=6. A generic central plane (c=0) meets exactly six octants with two-dimensional relative interior. Threshold equalities and normals with a zero coordinate are boundary cases and must be treated separately. For c<0, reverse all signs and replace c by |c|.

## 6. Conditional distribution under an explicit sampling law

Suppose n is uniform on S^2, while c is independent and uniform on (-1,1). By sign symmetry let u=|c| be uniform on [0,1]. Sort p_i=n_i^2 as a<=b<=d. Away from threshold equalities,
\[
N=1+\mathbf1\{u^2<b\}+\mathbf1\{u^2<d\}
+\mathbf1\{u^2<1-a\}+\mathbf1\{u^2<1-b\}+\mathbf1\{u^2<1-d\}.
\]
Let r_1<=...<=r_5 be the sorted values of {b,d,1-a,1-b,1-d}, and s_j=sqrt(r_j). Then, conditionally on n,
\[
\begin{array}{ll}
P(N=6\mid n)=s_1,&P(N=5\mid n)=s_2-s_1,\\
P(N=4\mid n)=s_3-s_2,&P(N=3\mid n)=s_4-s_3,\\
P(N=2\mid n)=s_5-s_4,&P(N=1\mid n)=1-s_5.
\end{array}
\]
Averaging over the sphere gives an exact integral representation of the unconditional distribution. No closed-form evaluation of all probabilities is asserted.

The conditional-mean reduction is
\[
\boxed{
E[N]=\frac52+\frac{3\pi}{4}
-E\left[\min(|n_1|,|n_2|,|n_3|)\right].
}
\]
Any decimal estimate for the remaining spherical expectation is NUMERIC unless separately evaluated exactly. The sampling measure is essential: a different law for n or c gives a different distribution.

## 7. Generalization to d Cartesian dimensions

Let n in S^{d-1} subset R^d have all coordinates nonzero and consider
\[
\Pi(n,c)=\{x:n\cdot x=c\},\qquad 0<c<1.
\]
There are 2^d orthants. With the same strict-interior convention, the number cut by the hyperplane section of S^{d-1} is
\[
\boxed{
N_d(n,c)=
\sum_{\varnothing\ne A\subsetneq[d]}
\mathbf1\!\left(c^2<\sum_{i\in A}n_i^2\right)
+\mathbf1\!\left(c>\min_i|n_i|\right).
}
\]
For a generic central hyperplane c=0, exactly 2^d-2 orthants have interior intersection: only the two opposite orthants aligned and anti-aligned with the normal are excluded. In six dimensions this is 64-2=62.

There are therefore two distinct counts:
- 64 sign orthants / hexagrams in R^6;
- 62 orthants met in their interiors by a generic central hyperplane in R^6.

The number 62 is not the number of hexagrams and not the dimension of a Q6 subspace; it is a geometric section count.

## 8. Incidence geometry: Fano, Desargues, Pappus, Singer

The seven nonzero vectors of F_2^3 are the points of PG(2,2); its seven two-dimensional subspaces are the lines. GL(3,2) preserves this incidence structure. A Singer subgroup C_7 acts regularly on the seven points.

The finite projective plane PG(2,2) is Desarguesian because it is defined over the field F_2. Desargues' theorem is an incidence statement; it does not assert a metric relation among Cartesian octants.

Pappus' theorem is naturally stated in projective planes over commutative fields. In PG(2,2), textbook six-point Pappus configurations are too small and degenerate in many placements. A nondegenerate Pappus comparison should be made in a larger PG(2,q), with a specified specialization or subgeometry map back to Fano data.

The Cartesian sign-octant realization and the finite projective incidence action are different structures. To connect them, construct a target representation and an explicit intertwiner; do not identify GL(3,2) with the signed-coordinate symmetry group without proving the action is conjugate or equivariant.

## 9. Oblique spherical cut, hinged hemispheres, and octant coverage

A useful geometric experiment starts with the oblique equatorial plane
\[
\Pi_n=\{x:n\cdot x=0\},\qquad n=(1,1,1)/\sqrt3,
\]
rather than a coordinate plane, so the common rim is not contained in an octant boundary. Choose an orthonormal frame (u,v,n) and write
\[
C_0(t)=R(u\cos t+v\sin t).
\]
Select two distinct rim points
\[
p_\pm=R(u\cos\delta\pm v\sin\delta),\qquad0<\delta<\pi/2.
\]
Their chord defines a hinge axis with direction w=(p_+-p_-)/||p_+-p_-|| and pivot a=(p_++p_-)/2. Rotate the second hemispherical piece by Q=Rot(w,theta), and translate it by c=a-Qa. Its moved rim is
\[
C_1(t)=c+RQ(u\cos t+v\sin t).
\]
The hinge line is fixed by the rigid motion, so p_+,p_- remain two exact spatial contacts of the two rims.

For a sampled circle C_i, count strict Cartesian octants visited by points with xyz nonzero:
\[
N_{\rm oct}(C_i)=
\#\{(\operatorname{sgn}x,\operatorname{sgn}y,\operatorname{sgn}z):
(x,y,z)\in C_i,\ xyz\ne0\}.
\]
A proposed coverage constraint is N_oct(C_0)>=4 and N_oct(C_1)>=4, checked independently. The reference construction reports at least six strict octants for each circle; a numerical parameter scan must retain exact hinge contacts and reject configurations violating the coverage threshold.

Projected intersections in the xy-plane are not automatically spatial intersections. At every projected crossing, report the 3D gap; only zero gap denotes a true contact.

## 10. Relation to the Fano product-incidence spectrum

This note supplies the real-coordinate layer complementary to 01_exact_product_incidence_spectrum.md:
- Fano incidence acts on the seven nonzero trigram labels;
- the zero trigram remains a separate eighth label;
- each trigram is also a Cartesian sign-octant label;
- a hexagram is an ordered pair of such labels, equivalently a six-dimensional orthant;
- the product Fano Gram operator acts on the 64 ordered pairs.

The octant-section count N(n,c) is an observable on one trigram/octant factor. A full-hexagram observable must specify how the two factors are coupled, for example (N_-,N_+) or a declared function F(N_-,N_+). The choice is additional model structure, not implied by the encoding.

The finite spectrum 81^(1),18^(12),4^(36),0^(15) does not by itself determine the continuum sphere, the plane-offset measure, or the sqrt(3) vesica ratio. The geometric bridge remains an explicit equivariant reconstruction problem.

## 11. Status labels

- PROVED / EXACT_COMBINATORIAL: bit-to-sign bijection, 8 trigram labels, 64 ordered pairs, Fano incidence facts, plane/sphere secancy, two-plane intersection criterion, generic octant-section count, and central 2^d-2 count.
- NUMERIC: sampled octant coverage of a particular hinged-circle configuration and any Monte Carlo estimate of the conditional mean.
- OPEN: an equivariant map joining the full GL(3,2) Fano action to Cartesian octant geometry; a canonical coupling of the two trigram octant observables; a reconstruction of the vesica metric from finite projective/spectral data.
