# Tree Grid–Kristall: equivariant incidence and reduced Laplacians

**Date:** 2026-12-25  
**Status:** mathematical research note; abstract results proved under stated hypotheses; canonical Tree Grid incidence and numerical spectrum remain OPEN.  
**Repository workflow:** attached to the existing Krystal Spiral / 12 Tree Grid PR. No merge is performed.

## 1. Primary combinatorial object

The Tree Grid is taken as the primary combinatorial structure. We do **not** impose a 12-cycle (C_{12}), and we do not invent adjacencies.

Let the twelve labelled centres be
\[
V_{12}=\{1,2,\ldots,12\},
\qquad \sigma(i)=13-i.
\]
The six paired labels are
\[
(1,12),(2,11),(3,10),(4,9),(5,8),(6,7).
\]
A distinct central node (O), when included in the model, is fixed by the north–south involution. Its incidence with the twelve centres must be read from the canonical Tree Grid diagram; it is not assumed here.

The edge set (E), orientation convention, and any higher-cell data are inputs still to be reconstructed from the primary diagram. The involution must preserve the underlying unoriented incidence relation.

## 2. Vertex representation and its two sectors

On the real vector space with basis (e_1,\ldots,e_{12}), define
\[
P_Ve_i=e_{13-i}.
\]
Then
\[
P_V^2=I_{12},\qquad \det(P_V)=(-1)^6=1.
\]
The eigenspaces are
\[
V_+=\ker(P_V-I),\qquad V_-=\ker(P_V+I),
\]
and
\[
\mathbb R^{12}=V_+\oplus V_-,
\qquad \dim V_+=\dim V_-=6.
\]
Convenient orthonormal bases are
\[
q_i^+=\frac{e_i+e_{13-i}}{\sqrt2},\qquad
q_i^-=\frac{e_i-e_{13-i}}{\sqrt2},
\quad i=1,\ldots,6.
\]
Let (Q_+) and (Q_-) be the corresponding (12\times6) matrices and (Q=(Q_+\mid Q_-)). Then
\[
Q^TQ=I_{12},\qquad
Q^TP_VQ=\operatorname{diag}(I_6,-I_6).
\]

If the distinct central node (O) is included and fixed, the vertex representation is (\mathbb R^{12}\oplus\mathbb RO), with sector dimensions (7+6), not (6+6).

## 3. Oriented incidence and equivariance

Choose an orientation for each edge. For an oriented edge (e=(i,j)), set
\[
\partial_1(e)=e_j-e_i.
\]
Let (P_E) denote the induced signed permutation on oriented edges: it maps an edge to its reflected edge, with a minus sign exactly when the chosen orientation is reversed by reflection.

The correct compatibility condition is
\[
\boxed{P_V\partial_1=\partial_1P_E.}
\]
Equivalently, for the incidence matrix (B),
\[
P_VB=BP_E.
\]
This condition requires the edge set to be invariant under the involution and the edge action to be defined with orientation signs. It is not yet a verified property of the canonical Tree Grid until its actual edges are transcribed.

Since (P_V^2=P_E^2=I), define
\[
\Pi_V^\pm=\frac{I\pm P_V}{2},\qquad
\Pi_E^\pm=\frac{I\pm P_E}{2}.
\]
Equivariance gives
\[
\partial_1\Pi_E^\pm=\Pi_V^\pm\partial_1.
\]
Therefore
\[
\partial_1(E_+)\subseteq V_+,
\qquad
\partial_1(E_-)\subseteq V_-.
\]
In symmetry-adapted bases, the incidence map is block diagonal. This is an abstract theorem conditional on the equivariance hypothesis.

### Edges joining paired vertices

For an edge joining a paired pair, (e=(i,13-i)), reflection fixes the underlying unoriented edge but reverses its orientation. Hence
\[
P_Ee=-e,
\qquad
\partial_1e=e_{13-i}-e_i=-\sqrt2q_i^-.
\]
Thus this edge lies in the antisymmetric edge sector and its boundary lies in (V_-).

## 4. Laplacian decomposition

Let
\[
L=BB^T
\]
be the combinatorial vertex Laplacian of the undirected graph (equivalently (L=\partial_1\partial_1^*), with the chosen Euclidean inner products). From incidence equivariance and orthogonality of the signed permutation representations,
\[
P_VL=LP_V.
\]
Consequently,
\[
Q^TLQ=
\begin{pmatrix}
L_+&0\\
0&L_-
\end{pmatrix},
\qquad
L_+=Q_+^TLQ_+,
\quad L_-=Q_-^TLQ_-.
\]
Writing entries in the original twelve-centre basis,
\[
(L_+)_{ij}=\frac12\bigl(
L_{ij}+L_{i,13-j}+L_{13-i,j}+L_{13-i,13-j}
\bigr),
\]
\[
(L_-)_{ij}=\frac12\bigl(
L_{ij}-L_{i,13-j}-L_{13-i,j}+L_{13-i,13-j}
\bigr).
\]
Using (P_VL=LP_V), these simplify to
\[
\boxed{(L_+)_{ij}=L_{ij}+L_{i,13-j}},
\qquad
\boxed{(L_-)_{ij}=L_{ij}-L_{i,13-j}}.
\]
These are exact formulas, but their numerical entries cannot be evaluated until the canonical edge set is known.

### Adjacency-block form

Order vertices as (1,\ldots,6,12,\ldots,7), i.e. by paired representatives. If the graph is undirected and invariant under reflection, its adjacency matrix has block form
\[
A_{\rm full}=\begin{pmatrix}A&C\\C&A\end{pmatrix},
\qquad A=A^T,\quad C=C^T.
\]
The degree matrix has paired blocks (D,D), where (D=\operatorname{diag}(d_1,\ldots,d_6)). Therefore
\[
L_+=D-A-C,
\qquad
L_-=D-A+C.
\]
The (C) block records links from a representative to the reflected representatives; its sign changes between the two sectors.

## 5. Spectral consequences

The orthogonal block decomposition gives
\[
\operatorname{Spec}(L)
=\operatorname{Spec}(L_+)\cup\operatorname{Spec}(L_-),
\]
including multiplicities.

If the twelve-vertex graph is connected, its Laplacian kernel is the one-dimensional space of constant vectors. The constant vector is symmetric under (P_V). Hence
\[
\dim\ker L_+=1,\qquad \dim\ker L_-=0.
\]
This conclusion is conditional on connectedness of the twelve-centre graph. If the central node (O) is included, the full (13\)-vertex Laplacian and its sector dimensions must be treated separately; the (6+6) statement applies only to the twelve-centre subspace.

## 6. Kristall reflection exchange

For the planar candidate operators
\[
K_+=\sqrt2R_{\pi/4},\qquad
K_-=\sqrt2R_{-\pi/4},\qquad
S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\]
the identity (SR_\theta S^{-1}=R_{-\theta}) gives
\[
SK_+S^{-1}=K_-,
\qquad SK_-S^{-1}=K_+.
\]
This is an exact algebraic reflection-exchange identity. It does not by itself establish that the canonical Tree Grid assigns these operators to its actual edges. Such an assignment must satisfy the edge equivariance rule
\[
K_{\sigma_E(e)}=SK_eS^{-1}.
\]
An edge fixed by the reflected **unoriented** edge action cannot be assigned only (K_+) or only (K_-) if its operator is required to be individually invariant under conjugation by (S); a different reflection-compatible operator or a more detailed orientation/transport convention would be needed.

## 7. Tree Grid topology and cycles

The name “Tree Grid” is not used here as a proof that the graph is a mathematical tree. The actual incidence diagram must decide whether the graph is a tree, a graph with cycles, or a richer cell complex. If it is a connected tree, it has no nontrivial graph cycles and its graph holonomy is trivial for flat edge transport. If it contains cycles, cycle holonomy becomes a genuine additional invariant. No cycle structure is assumed in this note.

## 8. Epistemic status and next tasks

| Claim | Status |
|---|---|
| The involution (i\mapsto13-i) is an order-two permutation | PROVED |
| Its twelve-dimensional representation splits (6+6) | PROVED |
| Equivariant incidence preserves the two sectors | PROVED under (P_VB=BP_E) |
| The Laplacian splits into (L_+\oplus L_-) | PROVED under graph invariance/equivariance |
| Reduced Laplacian formulas | PROVED symbolically |
| One zero mode in (L_+), none in (L_-) | PROVED if the twelve-centre graph is connected |
| Canonical Tree Grid edge set and adjacency blocks (A,C) | OPEN |
| Numerical (L_+,L_-) and spectra | OPEN |
| Assignment of (K_\pm) to canonical edges | OPEN |
| Global Kristall spiral and cycle holonomy | OPEN; depends on actual topology and transport |

### Next concrete operation

Transcribe the canonical Tree Grid diagram into an explicit, oriented edge list, including the status of the central node (O). Then:
1. construct (B) and the induced signed edge permutation (P_E);
2. test (P_VB=BP_E) exactly;
3. compute (A,C,L_+,L_-) and their exact spectra where feasible;
4. assign Kristall transports and test edge equivariance;
5. only then investigate path dependence, cycles, and global spiral geometry.

No Lean compilation, automated test, or CI verification is claimed by this research note.
