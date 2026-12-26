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
W=\{x=(x_0,\ldots,x_6):\sum_{j=0}^6x_j=0\}.
\]
Define the centered point vectors
\[
r_j=e_j-\frac17\mathbf1\in W.
\]
They satisfy \(\sum_jr_j=0\) and \(\langle r_i,r_j\rangle=\delta_{ij}-1/7\). Thus the seven Fano points are represented equivariantly by the vertices of a regular 6-simplex in \(W\).

## 2. Singer Fourier projection to a Euclidean plane

Put \(\theta_j=2\pi j/7\), and define
\[
\Phi_\rho(x)=\rho\left(\sum_{j=0}^6x_j\cos\theta_j,\sum_{j=0}^6x_j\sin\theta_j\right),\quad \rho>0.
\]
Since the sums of the seven cosine and sine values vanish,
\[
\Phi_\rho(r_j)=\rho(\cos\theta_j,\sin\theta_j).
\]
The seven Fano points project to a regular heptagon of circumradius \(\rho\).

Let \(P e_j=e_{j+1}\), and let \(R_{2\pi/7}\) be planar rotation by \(2\pi/7\). Direct substitution gives the exact intertwining identity
\[
\boxed{\Phi_\rho(Px)=R_{2\pi/7}\Phi_\rho(x).}
\]
The map is surjective and has a four-dimensional kernel. On \(W\), the real Singer representation decomposes into three invariant planes with frequency pairs \(\{1,6\},\{2,5\},\{3,4\}\). The map selects the first Fourier plane and annihilates the other two.

## 3. Exact barycenter and vesica placement

For two equal circles of radius \(R\), with centers separated by \(R\), their common lens is centrally symmetric. Its area centroid is the midpoint of the two circle centers and the midpoint of the common chord; call it \(G_V\).

Translate the Fourier image:
\[
\Psi_\rho(x)=G_V+\Phi_\rho(x).
\]
Then
\[
\frac17\sum_{j=0}^6\Psi_\rho(r_j)=G_V.
\]
Thus the Singer orbit of the seven Fano points has exactly the vesica barycenter as its planar centroid, for every \(\rho>0\). The construction is scale-independent.

The vesica's separate metric invariant is \(AB=\sqrt3R\). The Fourier intertwiner establishes the common center and cyclic seven-point orbit; it does not force \(\rho\), nor derive \(\sqrt3\) from the Singer eigenvalues.

## 4. What is preserved

The map preserves the Singer cyclic action, the seven-point orbit and cyclic order, the barycenter, and the selected Fourier mode. It does not preserve Fano lines as ordinary Euclidean straight lines, nor realize the full \(GL(3,2)\) action as planar rotations/reflections.

Each Fano line remains a labelled triple \(\{p_i,p_j,p_k\}\), whose image is a 3-uniform hyperedge on the heptagon. No Euclidean collinearity is asserted.

## 5. Obstruction to a full Cartesian isometric action

The group \(GL(3,2)\) has order 168. The orthogonal symmetry group of a Cartesian cube in \(\mathbb R^3\), equivalently the signed permutation group on three coordinates, has order \(2^3 3!=48\). Since 168 does not divide 48, the full \(GL(3,2)\) cannot embed into this cube symmetry group.

There is still an exact combinatorial action on the eight octant labels: identify labels with \(b\in\mathbb F_2^3\) and let \(A\in GL(3,2)\) act by \(b\mapsto Ab\). This permutes the labels and fixes zero, but is generally not induced by a rigid Euclidean symmetry of the Cartesian sphere or cube.

The consistent architecture is therefore
\[
GL(3,2)\curvearrowright\{\text{Fano points and incidences}\},
\qquad C_7\curvearrowright\{\text{planar Fourier image}\}.
\]
The second is a restriction of the first followed by a Singer-equivariant projection.

## 6. Cartesian octants and six-bit states

The bit/sign bijection \(b\mapsto((-1)^{b_1},(-1)^{b_2},(-1)^{b_3})\) labels the eight Cartesian octants. The seven nonzero bit vectors are Fano points; zero is the distinguished eighth label.

A hexagram \((b_L,b_R)\in\mathbb F_2^3\times\mathbb F_2^3\) labels an ordered pair of octants. Apply the Fourier construction separately to each nonzero Fano factor. A full 64-state planar observable still requires an explicit rule for zero factors and for coupling the two projected points.

## 7. Spectral operator

The Singer permutation satisfies \(P^7=I\). On \(W\), its eigenvalues are \(\zeta,\zeta^2,\ldots,\zeta^6\), where \(\zeta=e^{2\pi i/7}\). The real symmetric cycle operator
\[
L_S=2I-P-P^{-1}
\]
has eigenvalues \(2-2\cos(2\pi j/7)\), for \(j=1,2,3\), each with real multiplicity two. The Fourier map selects the \(j=1\) real eigenspace, with eigenvalue \(2-2\cos(2\pi/7)\).

## 8. Exact statements and open continuation

- **EXACT_REPRESENTATION:** \(GL(3,2)\) acts on the seven Fano points and preserves the centered simplex metric on \(W\).
- **EXACT_INTERTWINER:** \(\Phi_\rho P=R_{2\pi/7}\Phi_\rho\).
- **EXACT_GEOMETRIC:** the seven projected vertices form a regular heptagon with centroid \(G_V\), for every \(\rho>0\).
- **EXACT_OBSTRUCTION:** no faithful full \(GL(3,2)\) action by cube-preserving Euclidean isometries exists.
- **NOT CLAIMED:** Fano incidence lines become Euclidean straight lines; \(\sqrt3\), \(\pi\), or the golden ratio are derived from the finite Singer spectrum.
- **OPEN:** couple the two trigram Fourier projections into a 64-state operator with zero trigrams treated explicitly; compare its exchange symmetry and spectral sectors with the product-incidence Gram operator and spherical-section observables.
