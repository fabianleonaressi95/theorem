# Fano flags to the heptagonal bipyramid: an explicit Singer transport

**Status:** EXACT_COMBINATORIAL for the flag-edge bijection and its equivariance; EXACT_SPECTRAL for the spectrum derived below. This is not an incidence isomorphism between the Heawood graph and the bipyramid graph.

## 1. Cyclic Fano model

Work in \(\mathbb Z/7\mathbb Z\) and use the cyclic difference set
\[
D=\{0,1,3\}.
\]
Label the seven Fano points \(p_j\) and the seven lines \(\ell_k\) so that
\[
p_j\in\ell_k\quad\Longleftrightarrow\quad j-k\in D.
\]
Thus the 21 flags are indexed without repetition by
\[
F_{k,d}=(p_{k+d},\ell_k),\qquad k\in\mathbb Z_7,\ d\in D.
\]
The Singer generator acts by \(F_{k,d}\mapsto F_{k+1,d}\).

Let \(B\) be the point-line incidence matrix, with rows indexed by \(j\) and columns by \(k\):
\[
B_{jk}=\mathbf1_{j-k\in D}.
\]
The difference-set property gives
\[
BB^{\mathsf T}=2I_7+J_7,
\qquad \operatorname{Spec}(BB^{\mathsf T})=\{9^{(1)},2^{(6)}\}.
\]

## 2. Bipyramid and the explicit edge transport

Let the bipyramid have vertices
\[
N,S,V_0,\ldots,V_6
\]
and edges
\[
E_k=\{V_k,V_{k+1}\},\quad
N_k=\{N,V_k\},\quad
S_k=\{S,V_k\}.
\]
Define
\[
\Phi(F_{k,0})=E_k,\qquad
\Phi(F_{k,1})=N_k,\qquad
\Phi(F_{k,3})=S_k.
\]
This is a bijection: the three values of \(d\) map to three disjoint seven-edge families, and the index \(k\) is retained. It is Singer-equivariant because
\[
\Phi(F_{k+1,d})=\sigma(\Phi(F_{k,d})),
\]
where \(\sigma\) increments every equatorial index and fixes the two apices.

Choose the flag-column order
\[
(F_{0,0},\ldots,F_{6,0},F_{0,1},\ldots,F_{6,1},F_{0,3},\ldots,F_{6,3})
\]
and the edge-row order
\[
(E_0,\ldots,E_6,N_0,\ldots,N_6,S_0,\ldots,S_6).
\]
In these orders the transport matrix is explicitly
\[
T=\operatorname{diag}(I_7,I_7,I_7)=I_{21}.
\]
If instead flags are ordered by \(k\) first and then \(d\), \(T\) is the corresponding shuffle permutation. With \(C_7\) the cyclic shift matrix, the Singer matrices in the displayed block orders are
\[
P_F=P_E=\operatorname{diag}(C_7,C_7,C_7),
\]
so
\[
T^{\mathsf T}T=TT^{\mathsf T}=I_{21},
\qquad TP_F=P_ET.
\]
If \(A\) is the 9-by-21 bipyramid endpoint-incidence matrix, then \(AT\) is that same endpoint-incidence data expressed in flag-column coordinates. This is a transport of the **21-element edge/flag sets**, not a graph isomorphism.

## 3. Vertex-edge incidence operator of the bipyramid

Let \(A\in\{0,1\}^{9\times21}\) be the unsigned vertex-edge incidence matrix of the bipyramid: column \(e\) has a 1 at each of its two endpoints. Put
\[
Q_{\rm bip}=AA^{\mathsf T}.
\]
Its diagonal entries are vertex degrees; its off-diagonal entries are 1 exactly for adjacent vertices.

The seven equatorial vertices induce a cycle. Each has degree 4, while each apex has degree 7. In the Fourier decomposition for the cyclic action, the six nonconstant real Fourier modes on the equator give
\[
4+2\cos(2\pi m/7),\qquad m=1,2,3,
\]
each with real multiplicity two. On the constant equatorial mode and the symmetric apex mode, the remaining matrix is
\[
\begin{pmatrix}6&\sqrt{14}\\\sqrt{14}&7\end{pmatrix},
\]
whose eigenvalues are \((13\pm\sqrt{57})/2\). The antisymmetric apex mode has eigenvalue 7. Therefore
\[
\boxed{
\operatorname{Spec}(Q_{\rm bip})=
\left\{
\left(\frac{13+\sqrt{57}}2\right)^{(1)},
\left(\frac{13-\sqrt{57}}2\right)^{(1)},
7^{(1)},
\left(4+2\cos\frac{2\pi m}{7}\right)^{(2)}_{m=1,2,3}
\right\}.}
\]
The characteristic polynomial can equivalently be written
\[
\chi_{Q_{\rm bip}}(x)
=(x-7)(x^2-13x+28)
\left((x-4)^3+(x-4)^2-2(x-4)-1\right)^2.
\]
The cubic factor uses the minimal polynomial of \(2\cos(2\pi/7)\).

## 4. Why this is not an incidence isomorphism

The Fano point-line incidence graph (the Heawood graph) has 14 vertices, all of degree 3, and 21 edges. The bipyramid graph has 9 vertices with degree sequence
\[
(7,7,4,4,4,4,4,4,4).
\]
Consequently no graph isomorphism can identify the two incidence structures. The Singer-equivariant bijection \(\Phi\) identifies their 21-element edge/flag sets only.

In matrix terms, the Heawood vertex-edge incidence matrix has size \(14\times21\), whereas \(A\) has size \(9\times21\). The column transport \(T\) does not supply a row-space identification, and no such identification can preserve endpoint incidence because the vertex-degree data differ.

## 5. Relation to the vesica and the two meanings of nine

For two radius-\(R\) circles whose centers are separated by \(R\), the two vesica intersections are at distance \(\sqrt3R/2\) on either side of the midpoint of the centers. Embed the circle plane in \(\mathbb R^3\), and choose coordinates so that the two intersections become
\[
N=(0,0,h),\qquad S=(0,0,-h),\qquad h=\sqrt3R/2.
\]
Place the regular heptagon in the perpendicular plane \(z=0\), centered at the origin:
\[
V_k=\rho\bigl(\cos(2\pi k/7),\sin(2\pi k/7),0\bigr).
\]
Then \(\sum_{k=0}^6V_k=0\) and \(N+S=0\), so the nine-vertex barycenter is exactly
\[
\frac19\left(\sum_{k=0}^6V_k+N+S\right)=0.
\]
The scale \(\rho>0\) is independent of the apical height \(h\); this barycenter identity is affine and does not determine the heptagon's radius.

There are two distinct occurrences of 9:
- the bipyramid has nine geometric vertices;
- the Fano Gram operator \(BB^{\mathsf T}\) has the simple eigenvalue 9 on the constant vector.

They coexist in the same construction but are not identified by the flag-edge bijection. In particular, the spectrum of \(AA^{\mathsf T}\) is the spectrum displayed in Section 3, not \(\{9,2\}\).

## 6. Exact scope of the result

- **PROVED / EXACT_COMBINATORIAL:** the 21-flag to 21-edge bijection and Singer equivariance.
- **EXACT_SPECTRAL:** the spectrum and characteristic polynomial of \(AA^{\mathsf T}\).
- **GEOMETRIC_CONSTRUCTION:** the symmetric placement of the two vesica intersections as bipyramid apices and the resulting zero vertex barycenter.
- **OPEN:** any stronger incidence-preserving or canonical geometric identification between the Fano plane and the bipyramid; the present construction does not assert one.
