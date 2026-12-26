# Double Singer Fourier map on the 64 hexagram states

**Companion to PR #1966.**  
**Status:** exact representation-theoretic construction. No numerical experiment is needed for the identities below.

## 1. The eight-state trigram module

Let
\[
E=\mathbb R e_\star\oplus\mathbb R^7,
\]
where \(e_\star\) is the distinguished zero-trigram state and \(e_0,\ldots,e_6\) label the seven nonzero vectors of \(\mathbb F_2^3\), ordered by a Singer cycle. Put
\[
c=\sum_{j=0}^6e_j,\qquad
W=\left\{\sum_jx_je_j:\sum_jx_j=0\right\}.
\]
Then
\[
E=Z\oplus C\oplus W,\quad
Z=\mathbb Re_\star,\ C=\mathbb Rc,\ \dim W=6.
\]
The Fano incidence Gram operator \(K_8\) acts by eigenvalues \(0,9,2\) on \(Z,C,W\), respectively. The Singer decomposition refines
\[
W=V_1\oplus V_2\oplus V_3,\qquad \dim V_i=2.
\]

## 2. Extend the planar Fourier map to all eight states

For \(\theta_j=2\pi j/7\), define
\[
F:E\longrightarrow\mathbb R^2
\]
on the basis by
\[
F(e_\star)=0,\qquad
F(e_j)=\rho(\cos\theta_j,\sin\theta_j).
\]
Then
\[
F(c)=\rho\sum_{j=0}^6(\cos\theta_j,\sin\theta_j)=0.
\]
Thus \(F\) kills both \(Z\) and \(C\), and its restriction to \(W\) is exactly the Singer Fourier map from the preceding note. It is an isomorphism \(V_1\to\mathbb R^2\) and vanishes on \(V_2\oplus V_3\).

This extension treats the zero trigram explicitly: it is sent to the zero vector, not confused with the centroid vector \(c\) of the seven nonzero trigrams. These are two different one-dimensional subspaces of \(E\), both in the kernel of \(F\), for different reasons.

## 3. The 64-state tensor map

Identify the hexagram state space with
\[
E\otimes E\cong\mathbb R^{8\times8}\cong\mathbb R^{64}.
\]
Define
\[
\boxed{\mathcal F=F\otimes F:
E\otimes E\longrightarrow\mathbb R^2\otimes\mathbb R^2.}
\]
On basis states,
\[
\mathcal F(e_a\otimes e_b)=F(e_a)\otimes F(e_b).
\]
In particular, every state with at least one zero trigram maps to zero. There are
\[
8+7=15
\]
such basis states (the \(8\) states with left factor zero, plus the \(7\) additional states with right factor zero and left factor nonzero). This is exactly the 15-dimensional zero eigenspace of \(K_8\otimes K_8\).

The map has rank four, and
\[
\operatorname{im}\mathcal F
=\mathbb R^2\otimes\mathbb R^2.
\]
However, its kernel is larger than the 15-dimensional zero eigenspace: it also kills the 13-dimensional positive-eigenvalue sector
\[
(C\otimes C)\oplus(C\otimes W)\oplus(W\otimes C)
\]
and the 32 dimensions of \(W\otimes W\) outside \(V_1\otimes V_1\). Hence
\[
\dim\ker\mathcal F=64-4=60.
\]
This distinction matters: \(\mathcal F\) is a selected spectral observable, not an isomorphism of the full 64-state module and not a factorization of the full product Gram operator.

## 4. Nine Singer blocks and the selected block

The mixed sector decomposes as
\[
W_L\otimes W_R
=\bigoplus_{i,j=1}^3 V_i^L\otimes V_j^R,
\]
with nine real four-dimensional blocks. The double Fourier map obeys
\[
\mathcal F|_{V_i^L\otimes V_j^R}=0
\quad\text{unless }(i,j)=(1,1),
\]
and
\[
\mathcal F|_{V_1^L\otimes V_1^R}:
V_1^L\otimes V_1^R\overset{\cong}{\longrightarrow}
\mathbb R^2\otimes\mathbb R^2.
\]
Thus it selects one of the nine blocks, not all nine. The remaining eight blocks form a 32-dimensional kernel of this observable.

For independent Singer generators on the two factors, equivariance is
\[
\mathcal F(P_L\otimes P_R)
=(R_{2\pi/7}\otimes R_{2\pi/7})\mathcal F.
\]
If the right factor is assigned the inverse Singer orientation, replace \(P_R\) and the right planar rotation by their inverses. This choice changes orientation convention, not the rank or block dimensions.

## 5. Exchange symmetry: 36 + 28 and 3 + 1

Let \(\tau(x\otimes y)=y\otimes x\) be factor exchange. Since the same Fourier map is used on both factors,
\[
\mathcal F\tau=\sigma\mathcal F,
\qquad \sigma(u\otimes v)=v\otimes u.
\]
The full 64-dimensional space splits into
\[
\operatorname{Sym}^2(E)\oplus\Lambda^2(E),
\qquad 36+28=64.
\]
The 15-dimensional zero-eigenvalue sector splits as \(8\) symmetric plus \(7\) antisymmetric dimensions. The positive spectral sector therefore splits as \(28\) symmetric plus \(21\) antisymmetric dimensions.

On the selected four-dimensional block,
\[
V_1\otimes V_1
=\operatorname{Sym}^2(V_1)\oplus\Lambda^2(V_1),
\qquad 3+1=4.
\]
Under \(\mathcal F\), these map isomorphically to
\[
\operatorname{Sym}^2(\mathbb R^2)
\oplus\Lambda^2(\mathbb R^2),
\qquad 3+1=4.
\]
The antisymmetric line is generated, in an oriented orthonormal basis \(u,v\) of the Fourier plane, by \(u\otimes v-v\otimes u\). It is the oriented area/bivector channel. The symmetric three-dimensional sector is the quadratic tensor channel.

For completeness, within all of \(W\otimes W\), the exchange split is
\[
\dim\operatorname{Sym}^2(W)=21,\qquad
\dim\Lambda^2(W)=15.
\]
It can be refined using \(W=V_1\oplus V_2\oplus V_3\): the three diagonal blocks contribute \(9\) symmetric and \(3\) antisymmetric dimensions; the three unordered off-diagonal pairs contribute \(12\) symmetric and \(12\) antisymmetric dimensions.

## 6. Relation to the product-incidence spectrum

For
\[
K_8|_Z=0,\quad K_8|_C=9I,\quad K_8|_W=2I,
\]
the tensor operator \(K_{64}=K_8\otimes K_8\) has:
\[
81^{(1)},\quad18^{(12)},\quad4^{(36)},\quad0^{(15)}.
\]
The rank-four map \(\mathcal F\) selects a four-dimensional subspace of the eigenvalue-\(4\) sector. It does not preserve the multiplicity \(36\) of that eigenvalue. The selected subspace is \(V_1^L\otimes V_1^R\); the other eight four-dimensional Singer blocks remain at eigenvalue \(4\) but are invisible to this particular Fourier observable.

Consequently, do not identify the four-dimensional Fourier image with the entire eigenvalue-\(4\) eigenspace. They are different objects.

## 7. Cartesian and spherical interpretation

A trigram \(b\in\mathbb F_2^3\) labels the Cartesian octant with signs \(((-1)^{b_1},(-1)^{b_2},(-1)^{b_3})\). The distinguished zero trigram labels the all-positive octant under this conventional bit map, but it is not a Fano point; to avoid a collision of meanings, the eight-state module uses \(e_\star\) for the distinguished state and the seven \(e_j\) for nonzero Fano points. If a different octant convention is chosen, it must be stated explicitly.

A hexagram labels an ordered pair of octants. The tensor Fourier map assigns a planar heptagon vector to each nonzero Fano factor and zero to the distinguished factor. Its output is a rank-one tensor for each basis pair with both factors nonzero:
\[
\rho^2\,u_j\otimes u_k.
\]
This is a four-coordinate tensor observable, not a point in the original three-dimensional sphere. Any identification with spherical sections, hinged hemispheres, or octant coverage needs an additional map from \(\mathbb R^2\otimes\mathbb R^2\) into the relevant geometric observable space. No such map is assumed here.

## 8. Exact results and next theorem

- **EXACT_DECOMPOSITION:** \(E=Z\oplus C\oplus V_1\oplus V_2\oplus V_3\), with dimensions \(1+1+2+2+2=8\).
- **EXACT_MAP:** \(\mathcal F=F\otimes F\) has rank \(4\), kernel dimension \(60\), and kills all 15 basis states with at least one distinguished zero factor.
- **EXACT_BLOCK_SELECTION:** only \(V_1^L\otimes V_1^R\) survives among the nine mixed Singer blocks.
- **EXACT_EXCHANGE:** the full domain splits \(36+28\), while the selected image splits \(3+1\).
- **EXACT_SPECTRAL_SEPARATION:** the selected block is four-dimensional inside the 36-dimensional eigenvalue-\(4\) sector of \(K_{64}\).
- **OPEN:** construct a geometrically justified map from the four tensor coordinates to the spherical-section observables, and compare its induced quadratic form with the Fano product-incidence Gram operator. This must not be inferred solely from matching dimensions or symmetry labels.
