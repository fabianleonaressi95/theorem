# Q6 Fano–Singer product incidence: exact 64-state spectrum

**Date:** 2026-12-25  
**Status:** `EXACT_COMBINATORIAL` for the incidence identities and spectrum; geometric reconstruction of the vesica remains `OPEN`.

## 1. Fano incidence matrix

Let (V=\mathbb F_2^3\setminus\{0\}), the seven points of (PG(2,2)). Its seven lines are the triples
\[
L(u,v)=\{u,v,u+v\},\qquad u\ne v,\quad u,v\in V.
\]
Let (B\in\{0,1\}^{7\times7}) be the point-line incidence matrix.

Every point is on three lines, and every pair of distinct points is on exactly one common line. Hence
\[
(BB^{\mathsf T})_{p,q}=\begin{cases}3&p=q,\\1&p\ne q,\end{cases}
\quad\Longrightarrow\quad
\boxed{BB^{\mathsf T}=2I_7+J_7.}
\]
Thus (K_7:=BB^{\mathsf T}) has eigenvalue (9) on the constant line and eigenvalue (2) on the six-dimensional zero-sum subspace:
\[
\operatorname{Spec}(K_7)=\{9^{(1)},2^{(6)}\}.
\]

## 2. Adjoin the zero trigram

The zero vector is not a Fano point. To represent all eight trigrams, adjoin it as a separate isolated state:
\[
\widetilde B=\begin{pmatrix}0_{1\times7}\\B\end{pmatrix}\in\{0,1\}^{8\times7},
\qquad
K_8=\widetilde B\widetilde B^{\mathsf T}
=\begin{pmatrix}0&0\\0&2I_7+J_7\end{pmatrix}.
\]
Therefore
\[
\operatorname{Spec}(K_8)=\{9^{(1)},2^{(6)},0^{(1)}\},
\qquad \operatorname{rank}K_8=7.
\]
The zero trigram is retained as a distinct coordinate; it is not identified with a Fano point.

## 3. Product incidence on the 64 ordered pairs

Identify the 64 hexagrams with ordered pairs of trigrams:
\[
\mathbb F_2^6\cong\mathbb F_2^3\times\mathbb F_2^3.
\]
Use the product incidence matrix
\[
\mathcal B=\widetilde B\otimes\widetilde B\in\{0,1\}^{64\times49},
\qquad
K_{64}=\mathcal B\mathcal B^{\mathsf T}
=K_8\otimes K_8.
\]
This is a specific product-incidence Gram operator. It is not the adjacency matrix or Laplacian of the six-cube.

The eigenvalues of a Kronecker product are pairwise products, with multiplicities multiplied. Consequently
\[
\boxed{\operatorname{Spec}(K_{64})
=\{81^{(1)},18^{(12)},4^{(36)},0^{(15)}\}.}
\]
In particular,
\[
\operatorname{rank}K_{64}=49,
\]
\[
\operatorname{tr}K_{64}=81+12\cdot18+36\cdot4=441,
\]
\[
\operatorname{tr}(K_{64}^2)=81^2+12\cdot18^2+36\cdot4^2=9261.
\]
These identities are exact consequences of the incidence construction, not numerical approximations.

## 4. Full invariant-subspace decomposition

Let (E_0\) be the coordinate line of the zero trigram, (C\) the constant line on the seven Fano points, and
\[
W=\{x\in\mathbb R^7:\sum_{p\in V}x_p=0\}.
\]
Then
\[
\mathbb R^8=E_0\oplus C\oplus W,
\quad \dim(E_0,C,W)=(1,1,6),
\]
and (K_8) acts on these three summands by (0,9,2), respectively. Tensoring gives
\[
\mathbb R^{64}=
(C\otimes C)\oplus(C\otimes W)\oplus(W\otimes C)
\oplus(W\otimes W)\oplus\ker K_{64},
\]
with dimensions
\[
\boxed{64=1+6+6+36+15.}
\]
The first four summands are the nonzero spectral sector of dimension (49=1+6+6+36); the remaining 15 dimensions are the kernel, consisting of pairs with at least one zero-trigram factor. This distinction corrects the shorthand (1+6+6+36=64), which is false: that sum is 49.

## 5. Fano metric uniqueness: precise statement

The natural action of (GL(3,2)) on the seven nonzero vectors is 2-transitive: any ordered pair of distinct nonzero vectors is linearly independent over (mathbb F_2), and any such pair can be sent to any other by an invertible linear map.

If a real symmetric (7\times7) matrix (Q) is invariant under this permutation action, 2-transitivity forces all diagonal entries to be equal and all off-diagonal entries to be equal. Thus (Q=aI+b(J-I)). On (W=\mathbf1^\perp), this restricts to ((a-b)I). If positive definite, (a-b>0). Therefore the (GL(3,2))-invariant positive-definite inner product on (W) is unique up to a positive scalar.

This proves uniqueness of the invariant Euclidean form on the six-dimensional augmentation representation. It does **not** by itself construct a faithful seven-point Euclidean realization in the plane, nor derive the vesica ratio \(\sqrt3\), \(\pi\), or \(\varphi\).

## 6. Singer decomposition and the mixed sector

A Singer subgroup (C_7\le GL(3,2)) acts regularly on the seven Fano points. On the real six-dimensional space (W), its representation decomposes into three real irreducible two-dimensional rotation planes:
\[
W=V_1\oplus V_2\oplus V_3.
\]
Consequently,
\[
W_L\otimes W_R
=\bigoplus_{i,j=1}^3 V_i^L\otimes V_j^R,
\]
a decomposition into nine four-dimensional real blocks. This is a Singer-adapted decomposition; the full product group (GL(3,2)\times GL(3,2)) need not preserve each individual block.

The (C_7)-invariant inner product on (W) alone is not unique up to scale: the three real rotation planes may carry independent positive scale factors. Full (GL(3,2))-invariance forces these factors to agree.

## 7. Exchange involution and the 36+28 split

Let (S(x\otimes y)=y\otimes x) be the swap of the two eight-state factors. On all of \(\mathbb R^8\otimes\mathbb R^8\), the symmetric and antisymmetric eigenspaces have dimensions
\[
\dim\operatorname{Sym}^2(\mathbb R^8)=36,
\qquad
\dim\Lambda^2(\mathbb R^8)=28.
\]
The operator (K_{64}=K_8\otimes K_8) commutes with (S).

Within the nonzero spectral sector:
- (C\otimes C) contributes (1) symmetric dimension;
- ((C\otimes W)\oplus(W\otimes C)) contributes (6) symmetric and (6) antisymmetric dimensions;
- (W\otimes W) contributes (\operatorname{Sym}^2(W)) of dimension (21) and (\Lambda^2(W)) of dimension (15).

The kernel contributes (8) symmetric and (7) antisymmetric dimensions: one symmetric (E_0\otimes E_0), plus the symmetric/antisymmetric combinations of (E_0\otimes(C\oplus W)) and its swap. Totals:
\[
\dim S_+=1+6+21+1+7=36,
\qquad
\dim S_-=6+15+7=28.
\]
This (36+28) exchange decomposition is distinct from the (1+6+6+36+15) spectral decomposition, though the two can be refined simultaneously because (K_{64}) commutes with the swap.

## 8. Operator distinctions and open geometric bridge

Do not conflate:
1. (K_{64}), the product Fano-incidence Gram operator defined here;
2. the graph Laplacian of the six-cube;
3. the cellular Laplacian on 1-cochains/forms;
4. higher cellular Laplacians built from incidence maps between cells.

The vesica construction gives the exact metric relation (AB/R=\sqrt3) for two equal circles whose centers are separated by (R). The present Fano product spectrum does not yet derive that ratio. A future bridge must specify an equivariant map, projection, or reconstruction operator from the Fano representation to the planar vesica configuration and prove which invariants it preserves.

## 9. Status

- **EXACT_COMBINATORIAL:** Fano incidence identity (BB^{\mathsf T}=2I+J).
- **EXACT_COMBINATORIAL:** product Gram spectrum (81^{(1)},18^{(12)},4^{(36)},0^{(15)}), rank, trace and squared trace.
- **EXACT_REPRESENTATION:** (GL(3,2))-invariant positive-definite form on (W) unique up to scale.
- **EXACT_REPRESENTATION:** Singer (2+2+2) decomposition of (W), and nine (4)-dimensional blocks in (W_L\otimes W_R).
- **EXACT_COMBINATORIAL:** exchange split (36+28), with the detailed refinement above.
- **OPEN:** a structure-preserving geometric reconstruction linking this Fano product model to the vesica and deriving its metric constants.
