# Explicit Singer spectral intertwiner: Fano points, Cartesian octants, and the vesica barycenter

**Companion to PR #1966.**  
**Status:** exact for the finite representation, Fourier intertwiner, regular-heptagon image, and symmetry obstruction. The identification with the original Fano line incidence in the Euclidean plane remains combinatorial (as labelled triples), not Euclidean collinearity.

## 1. The Fano point module

Let \(F=\mathbb F_2^3\setminus\{0\}\), with seven points. Choose a Singer element \(s\in GL(3,2)\), of order seven, and enumerate the points by
\[
p_j=s^j p_0,\qquad j\in\mathbb Z/7\mathbb Z.
\]
The real permutation module is \(\mathbb R^F\), with basis \(e_j\). Its augmentation subspace is
\[
W=\left\{x=(x_0,\ldots,x_6):\sum_{j=0}^6x_j=0\right\}.
\]
Define the centered point vectors
\[
r_j=e_j-\frac17\mathbf1\in W.
\]
They satisfy
\[
\sum_{j=0}^6r_j=0,\qquad
\langle r_i,r_j\rangle=\delta_{ij}-\frac17.
\]
Thus the seven Fano points are represented equivariantly by the vertices of a regular 6-simplex in the six-dimensional space \(W\). The \(GL(3,2)\)-action permutes these vectors and preserves their standard inner product.

## 2. Singer Fourier projection to a Euclidean plane

Put \(\theta_j=2\pi j/7\), and define
\[
\Phi_\rho:W\longrightarrow\mathbb R^2,\qquad
\Phi_\rho(x)=\rho\left(
\sum_{j=0}^6x_j\cos\theta_j,\,
\sum_{j=0}^6x_j\sin\theta_j
\right),
\quad \rho>0.
\]
Since the sums of the seven cosine and sine values vanish,
\[
\boxed{\Phi_\rho(r_j)=\rho(\cos\theta_j,\sin\theta_j).}
\]
The seven Fano point vectors therefore project to the vertices of a regular heptagon of circumradius \(\rho\).

Let \(P\) be the cyclic permutation induced by \(s\), with convention \(P e_j=e_{j+1}\), and let \(R_{2\pi/7}\) be planar rotation by \(2\pi/7\). Direct substitution gives
\[
\boxed{\Phi_\rho(Px)=R_{2\pi/7}\Phi_\rho(x).}
\]
This is the desired exact intertwining identity:
\[
\Phi_\rho\circ P=R_{2\pi/7}\circ\Phi_\rho.
\]

The kernel has dimension four. On \(W\), the real Singer representation decomposes as
\[
W=V_1\oplus V_2\oplus V_3,
\]
where the three invariant real planes correspond to frequency pairs
\[
\{1,6\},\quad\{2,5\},\quad\{3,4\}\pmod7.
\]
The map \(\Phi_\rho\) is, up to scale and the chosen orientation, the projection onto the first Fourier plane \(V_1\); it annihilates \(V_2\oplus V_3\). It is surjective.

## 3. Exact barycenter and vesica placement

For two equal circles of radius \(R\), with centers separated by \(R\), their common lens is centrally symmetric. Its area centroid is the midpoint of the two circle centers; it is also the midpoint of the common chord. Denote it by \(G_V\).

Translate the Fourier image by \(G_V\):
\[
\Psi_\rho(x)=G_V+\Phi_\rho(x).
\]
Then
\[
\Psi_\rho(r_j)=G_V+
\rho(\cos(2\pi j/7),\sin(2\pi j/7)).
\]
Because \(\sum_j r_j=0\), equivalently because the seven heptagon vertices sum to zero,
\[
\boxed{\frac17\sum_{j=0}^6\Psi_\rho(r_j)=G_V.}
\]
Thus the Fano point orbit under Singer has exactly the vesica barycenter as its planar centroid, for every \(\rho>0\). This is scale-independent and does not depend on choosing a special circle radius.

The vesica's separate metric invariant remains
\[
AB=\sqrt3\,R
\]
when the circle-center separation is \(R\). The Fourier intertwiner establishes the common center and cyclic seven-point orbit; it does not force \(\rho\), nor derive \(\sqrt3\) from the eigenvalues \(e^{2\pi i j/7}\).

## 4. What is preserved, and what is not

The map preserves:
- the Singer cyclic action exactly;
- the seven-point orbit and its cyclic order;
- the barycenter;
- the chosen Fourier mode and its planar rotation angle.

The map does not preserve:
- Fano lines as ordinary Euclidean straight lines;
- the full \(GL(3,2)\)-action as planar rotations/reflections;
- the other two Singer frequency planes, which lie in its kernel.

A Fano line \(L\subset F\) is still recorded as its labelled triple \(\{p_i,p_j,p_k\}\). Its image is the corresponding triple of heptagon vertices, regarded as a 3-uniform hyperedge. No claim is made that these three points are collinear in \(\mathbb R^2\). This distinction is essential because \(PG(2,2)\) is a finite projective plane over characteristic two, not a seven-point real projective configuration.

## 5. Obstruction to a full Cartesian isometric action

The full group \(GL(3,2)\) has order 168. The orthogonal symmetry group of a Cartesian cube in \(\mathbb R^3\), equivalently the signed permutation group on three coordinates, has order
\[
|B_3|=2^3\cdot3!=48.
\]
By Lagrange's theorem, a group of order 168 cannot embed into a group of order 48. Hence there is no faithful realization of the full \(GL(3,2)\) as Euclidean isometries preserving the Cartesian cube and its eight octants.

There is nevertheless an exact combinatorial action on the eight octant labels: identify labels with \(b\in\mathbb F_2^3\) and let \(A\in GL(3,2)\) act by \(b\mapsto Ab\). This permutes the eight labels and fixes zero, but in general it is not induced by a rigid Euclidean symmetry of the Cartesian sphere or cube.

Thus the consistent architecture has two layers:
\[
GL(3,2)\curvearrowright\{\text{Fano points and incidences}\},
\qquad
C_7\curvearrowright\{\text{planar Fourier image}\}.
\]
The second is a restriction of the first, followed by a Singer-equivariant projection.

## 6. Cartesian octants and six-bit states

The bit/sign bijection
\[
b=(b_1,b_2,b_3)\longmapsto
((-1)^{b_1},(-1)^{b_2},(-1)^{b_3})
\]
labels the eight Cartesian octants. The seven nonzero bit vectors are the seven Fano points; the zero bit vector is the distinguished eighth label, not a Fano point.

For a hexagram \((b_L,b_R)\in\mathbb F_2^3\times\mathbb F_2^3\), the two factors label an ordered pair of octants. The Fourier construction can be applied separately to each nonzero Fano factor. A full 64-state planar observable therefore requires an explicit rule for zero factors and for coupling the two projected points; it is not supplied automatically by \(\Phi_\rho\).

## 7. Spectral operator

The Singer permutation \(P\) satisfies \(P^7=I\). On the augmentation space \(W\), its eigenvalues are
\[
\zeta,\zeta^2,\ldots,\zeta^6,\qquad \zeta=e^{2\pi i/7}.
\]
The real symmetric cycle operator
\[
L_S=2I-P-P^{-1}
\]
has eigenvalues
\[
2-2\cos(2\pi j/7),\qquad j=1,2,3,
\]
each with real multiplicity two. The Fourier map \(\Phi_\rho\) selects the \(j=1\) real eigenspace of \(L_S\), with eigenvalue \(2-2\cos(2\pi/7)\). The other two real eigenspaces are the four-dimensional kernel of the projection.

This makes the planar heptagon a specific spectral observable of the Fano point module, not an arbitrary placement of seven points.

## 8. Exact statements and open continuation

- **EXACT_REPRESENTATION:** \(GL(3,2)\) acts on the seven Fano points and preserves the centered simplex metric on \(W\).
- **EXACT_INTERTWINER:** \(\Phi_\rho P=R_{2\pi/7}\Phi_\rho\).
- **EXACT_GEOMETRIC:** the seven projected vertices form a regular heptagon with centroid \(G_V\), for every \(\rho>0\).
- **EXACT_OBSTRUCTION:** no faithful full \(GL(3,2)\) action by cube-preserving Euclidean isometries exists, since \(168\nmid48\).
- **NOT CLAIMED:** Fano incidence lines become Euclidean straight lines; \(\sqrt3\), \(\pi\), or the golden ratio are derived from the finite Singer spectrum.
- **OPEN:** couple the two trigram Fourier projections into a 64-state operator while treating zero trigrams explicitly; then compare its exchange symmetry and spectral sectors with the product-incidence Gram operator and with the independently defined spherical-section observables.
