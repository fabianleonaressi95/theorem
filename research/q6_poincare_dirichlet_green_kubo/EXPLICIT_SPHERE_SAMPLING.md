# Explicit 64-point antipodal sampling of the sphere from Q6

**Status:** EXACT_FINITE_CERTIFICATE for nonzero images and 32 distinct antipodal axes. The construction is a candidate sampling set, not a spherical quadrature rule and not a continuum approximation theorem.

## 1. The map

Write each Q6 vertex as a sign vector

\[
s=(s_0,\ldots,s_5)\in\{-1,+1\}^6.
\]

Use the integer matrix \(A\in M_{3\times6}(\mathbb Z)\) whose columns are

\[
\begin{aligned}
a_0&=(1,-2,1)^T,&a_1&=(-1,-2,-1)^T,\\
a_2&=(-3,0,-3)^T,&a_3&=(-2,1,1)^T,\\
a_4&=(1,1,1)^T,&a_5&=(-3,-1,3)^T.
\end{aligned}
\]

Define

\[
v(s)=As=\sum_{i=0}^5s_i a_i,
\qquad
\boxed{\Phi(s)=\frac{As}{\|As\|}\in S^2.}
\]

The construction is algebraic up to the final normalization. All coordinates of \(v(s)\) are integers.

## 2. Exact antipodal property

Let \(\bar s=-s\), the antipodal/complement vertex of Q6. By linearity,

\[
v(\bar s)=A(-s)=-As=-v(s),
\qquad
\Phi(\bar s)=-\Phi(s).
\]

Thus the 64 vertices are organized into 32 complementary pairs, and their images are antipodal whenever \(As\ne0\).

## 3. Exact noncollision certificate

The companion script sphere_sampling_certificate.py enumerates all 64 sign vectors and checks using integer arithmetic:

1. \(As\ne0\) for every \(s\);
2. for every pair \(s\ne t\), if \(As\) and \(At\) are collinear, then \(t=-s\);
3. the 32 collinear pairs are exactly the 32 complementary pairs;
4. the matrix \(A\) has rank three, certified by a nonzero \(3\times3\) minor.

The collinearity test is exact: it checks whether the three integer coordinates of \((As)\times(At)\) all vanish. Hence it does not depend on floating-point tolerances.

It follows that \(\Phi\) gives 64 distinct points on the unit sphere, with exactly 32 antipodal pairs. Equivalently, the induced map from the 32 Q6 complement-pairs to the real projective plane of unoriented axes is injective.

## 4. What this construction does and does not establish

**Established by the finite certificate:**

- an explicit map from all 64 Q6 vertices to \(S^2\);
- no vertex maps to an undefined zero vector;
- no two vertices have the same spherical image;
- the Q6 complement involution is sent exactly to the antipodal map;
- the 32 antipodal axes are distinct.

**Not established:**

- equal-area distribution or a spherical design/quadrature property;
- invariance under the full automorphism group of Q6 as a subgroup of \(SO(3)\);
- preservation of Q6 adjacency as a uniform spherical edge length;
- equality or controlled approximation of the Q6 graph Dirichlet form and the spherical Dirichlet form;
- Mosco convergence (there is only one finite 64-point set here);
- convergence of Green operators or Green–Kubo coefficients.

In particular, the full hyperoctahedral automorphism group of Q6 is not being represented as a rotation group of this sphere. The exact symmetry asserted here is only the complement/antipodal involution. Any stronger symmetry must be separately specified and proved.

## 5. Next exact calculations

The next audit should compute, from the integer data:

1. all 192 Q6 edges and their spherical central angles;
2. the distribution of edge lengths and whether any Q6 edge classes have constant angle;
3. the weighted graph energy induced by these spherical chord/geodesic lengths;
4. the rank and spectrum of the sampling Gram matrix on selected low-degree spherical harmonics;
5. whether a smaller symmetry-compatible harmonic subspace admits a stable sampling inequality.

Only after these computations can the sample be used to formulate a finite-dimensional comparison of energies. A continuum theorem still requires a refining family of graphs and Mosco liminf/recovery proofs.
