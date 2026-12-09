# T171 — Linearized metric, infinitesimal rigid motions, and Fredholm compatibility

**Classification:** PROVED under the stated smoothness and compactness hypotheses. The geometric linearization and the Fredholm alternative are proved below. Application to the scalar Weingarten operator in the 2007 secondary document is conditional on independent verification of its coefficients, formal adjoint, measure, and kernel.

## 1. Linearized metric theorem

Let \(M\) be a \(C^2\) two-dimensional manifold and \(r:M\to\mathbb R^3\) a \(C^2\) immersion. Let \(V\) be a \(C^1\) vector field along \(r\), and set
\[
r_\varepsilon=r+\varepsilon V.
\]
Write \(r_i=\partial_i r\) and \(g_{ij}=\langle r_i,r_j\rangle\). Then
\[
\boxed{(D\mathcal G_r[V])_{ij}
=\langle D_iV,r_j\rangle+\langle r_i,D_jV\rangle.}
\]
Here \(D_iV\) is the ordinary derivative in the ambient space \(\mathbb R^3\). Consequently, \(V\) is an infinitesimal isometry if and only if this symmetric tensor vanishes identically.

### Proof

The induced metric of \(r_\varepsilon\) is
\[
g_{ij}(\varepsilon)
=\langle r_i+\varepsilon D_iV,\,
r_j+\varepsilon D_jV\rangle.
\]
Differentiating at \(\varepsilon=0\) gives the displayed formula. The equivalence with infinitesimal metric preservation is the definition of the vanishing first variation. \(\square\)

## 2. Ambient rigid motions lie in the kernel

For every constant vector \(a\in\mathbb R^3\) and every constant skew-symmetric matrix \(A\in\mathfrak{so}(3)\), the field
\[
V(p)=a+A r(p)
\]
satisfies \(D\mathcal G_r[V]=0\).

### Proof

Since \(D_iV=A r_i\),
\[
(D\mathcal G_r[V])_{ij}
=\langle Ar_i,r_j\rangle+\langle r_i,Ar_j\rangle
=\langle Ar_i,r_j\rangle+\langle r_i,-Ar_j\rangle=0,
\]
because \(A^T=-A\). Thus translations and infinitesimal rotations are always infinitesimal isometries. \(\square\)

This is an inclusion of the six-dimensional space of ambient Euclidean Killing fields in the kernel; equality requires an additional rigidity hypothesis and is not inferred from this calculation alone.

## 3. Fredholm compatibility theorem

Let \(M\) be a compact manifold without boundary, let \(d\mu\) be a smooth positive measure, and let
\[
L:H^2(M)\subset L^2(M,d\mu)\longrightarrow L^2(M,d\mu)
\]
be a self-adjoint elliptic differential operator of order two with smooth coefficients. Then for \(f\in L^2(M,d\mu)\), the equation
\[
Lu=f
\]
has a solution if and only if
\[
\boxed{\langle f,\psi\rangle_{L^2(d\mu)}=0
\quad\text{for every }\psi\in\ker L.}
\]
When a solution exists, it is unique modulo \(\ker L\).

### Proof

Ellipticity on a compact manifold implies that \(L\) is Fredholm as an operator \(H^2\to L^2\), so its range is closed and its kernel is finite-dimensional. For a densely defined operator,
\[
(\operatorname{Ran}L)^\perp=\ker L^*.
\]
Self-adjointness gives \(L^*=L\), hence
\[
\operatorname{Ran}L=(\ker L)^\perp.
\]
This proves the solvability criterion. If \(u_1,u_2\) are solutions, then \(L(u_1-u_2)=0\), so their difference belongs to the kernel. \(\square\)

## 4. Finite-kernel corollary

If, in addition,
\[
\ker L=\operatorname{span}\{\psi_1,\ldots,\psi_m\},
\]
where the displayed functions are linearly independent, then \(Lu=f\) is solvable exactly when
\[
\int_M f\psi_j\,d\mu=0,
\qquad j=1,\ldots,m.
\]
In particular, a three-dimensional kernel gives exactly three independent Fredholm compatibility conditions.

### Proof

The orthogonality condition in the preceding theorem need only be checked on a basis of the kernel. Linearity gives the equivalence. \(\square\)

## 5. Scope of the classical convex-rigidity theorem

The classical infinitesimal-rigidity theorem for closed strictly convex surfaces states that every sufficiently regular infinitesimal isometry is induced by an ambient Euclidean rigid motion. This is a separate, stronger statement than the kernel inclusion in Section 2. It is not reproved here; the historical sources to consult are W. Blaschke (1912) and H. Weyl (1917). The Weyl isometric-embedding problem and Caccioppoli's 1940 inversion argument for prescribed metrics are related but logically distinct existence questions.

## 6. Application boundary for the Weingarten scalar equation

A scalar characteristic equation obtained by eliminating components of \(V\) may have a kernel different in dimension and interpretation from the vector-valued kernel of the full linearized metric operator. Therefore the claim that a particular scalar operator has kernel exactly \(\operatorname{span}\{X,Y,Z\}\) must be verified for that operator and its declared measure. If verified, Section 4 yields the three compatibility integrals. The present record does not certify the transcription of equations (3.20)–(3.28) in the 2007 secondary PDF, nor does it claim that Caccioppoli originated the infinitesimal-flexion equation.

## References

- W. Blaschke, “Ein Beweis für die Unverbiegbarkeit geschlossener konvexer Flächen,” *Nachrichten von der Königlichen Gesellschaft der Wissenschaften zu Göttingen* (1912), 607–610.
- H. Weyl, “Über die Starrheit der Eiflächen und konvexer Polyeder,” *Sitzungsberichte der Preußischen Akademie der Wissenschaften zu Berlin* (1917), 250–266.
- R. Caccioppoli, “Ovaloidi di metrica assegnata,” *Commentationes Pontificiae Academiae Scientiarum* 4 (1940), 1–20.

**Epistemic boundary:** the first-variation identity, rigid-motion kernel inclusion, and abstract Fredholm criterion are proved. Equality of the geometric kernel with the rigid-motion space uses the classical convex-rigidity theorem. The specific scalar Weingarten reduction and its three-mode kernel remain conditional on a primary-source and operator audit.
