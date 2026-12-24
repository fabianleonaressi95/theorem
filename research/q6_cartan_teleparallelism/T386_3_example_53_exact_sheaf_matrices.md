# T386.3 — Exact weighted-sheaf matrices for Example 5.3 on the heptagonal bipyramid

**Purpose.** Fix the orientations, write every entry of the two weighted coboundary matrices, and give an exact rank/cohomology certificate. This note also corrects the phrase “trivial cohomology”: for the stated restriction maps the sheaf is isomorphic to the constant rank-one sheaf on S², so only the middle cohomology vanishes.

## 1. Indexing and orientations

Work over \\(\\mathbb Q\\), with the same matrices in \\(\\mathbb Z\\). Vertices are
\\[
A,B,v_0,\\ldots,v_6,\\qquad q_A=q_B=3,
\\quad(q_0,\\ldots,q_6)=(1,6,11,8,11,6,1),
\\]
with indices modulo 7. Edges, in this order, are
\\[
e_i=[v_i,v_{i+1}],\quad a_i=[A,v_i],\quad b_i=[B,v_i]
\\qquad (i=0,\\ldots,6).
\\]
Orient the faces by
\\[
U_i=[A,v_i,v_{i+1}],\qquad L_i=[B,v_{i+1},v_i].
\\]
Thus \\(\\partial U_i=e_i+a_i-a_{i+1}\\) and
\\(\\partial L_i=-e_i-b_i+b_{i+1}\\).

The restriction maps are multiplication by the weight of the opposite vertex: for a vertex-to-edge incidence, the other endpoint's weight; for an edge-to-triangle incidence, the vertex opposite that edge.

## 2. Explicit matrix entries

Rows of \\(D_0\\in M_{21\\times9}(\\mathbb Z)\\) are indexed by \\(e_i,a_i,b_i\\), columns by \\(A,B,v_0,\\ldots,v_6\\). Its only nonzero entries are
\\[
(D_0)_{e_i,v_i}=-q_{i+1},\quad
(D_0)_{e_i,v_{i+1}}=q_i,
\\]
\\[
(D_0)_{a_i,A}=-q_i,\quad(D_0)_{a_i,v_i}=q_A=3,
\\qquad
(D_0)_{b_i,B}=-q_i,\quad(D_0)_{b_i,v_i}=q_B=3.
\\]

Rows of \\(D_1\\in M_{14\\times21}(\\mathbb Z)\\) are indexed by \\(U_i,L_i\\), columns by \\(e_j,a_j,b_j\\). Its only nonzero entries are
\\[
(D_1)_{U_i,e_i}=q_A=3,\quad
(D_1)_{U_i,a_i}=q_{i+1},\quad
(D_1)_{U_i,a_{i+1}}=-q_i,
\\]
\\[
(D_1)_{L_i,e_i}=-q_B=-3,\quad
(D_1)_{L_i,b_i}=-q_{i+1},\quad
(D_1)_{L_i,b_{i+1}}=q_i.
\\]
All indices are modulo 7. These formulas are a complete sparse specification of both matrices, not merely a dimension count.

## 3. Exact chain identity and diagonal gauge

Let (S_0,S_1,S_2) be diagonal matrices on vertices, edges and faces, respectively, with
\\[
(S_0)_{v,v}=q_v^{-1},\qquad
(S_1)_{[u,v],[u,v]}=(q_uq_v)^{-1},\qquad
(S_2)_{[u,v,w],[u,v,w]}=(q_uq_vq_w)^{-1}.
\\]
Every restriction becomes the identity after this change of stalk coordinates. Equivalently,
\\[
S_1D_0S_0^{-1}=\partial_0,\qquad
S_2D_1S_1^{-1}=\partial_1,
\\]
where \\(\\partial_0,\\partial_1\\) are the ordinary oriented simplicial coboundary matrices (with the row/column convention fixed above). In particular,
\\[
D_1D_0=S_2^{-1}(\partial_1\partial_0)S_0=0.
\\]
This proves the chain identity exactly over \\(\\mathbb Q\\), and indeed over \\(\\mathbb Z\\) by the displayed entries.

Because all diagonal entries of the \\(S_k\\) are nonzero, the weighted and ordinary complexes are isomorphic. Since \\(B_7\\cong S^2\\),
\\[
\\operatorname{rank}D_0=8,\qquad
\\operatorname{rank}D_1=13,
\\]
and
\\[
(\\dim H^0_{\\mathcal F},\\dim H^1_{\\mathcal F},\\dim H^2_{\\mathcal F})
=(1,0,1).
\\]
Therefore “cohomology trivial” is not correct if it means vanishing in every degree. The precise valid statement is **middle cohomology vanishes** (and reduced degree-zero cohomology vanishes); top cohomology is one-dimensional. If the original Example 5.3 intended a different cohomology theory or boundary condition, that convention must be stated separately.

## 4. Reproducible exact-arithmetic script

The companion script `scripts/audits/q6_b7_example53_sheaf_exact.py` constructs these matrices with SymPy integer entries and asserts:
- shapes \\(21\\times9\\), \\(14\\times21\\);
- \\(D_1D_0=0\\) entrywise;
- rational ranks \\(8,13\\);
- Betti dimensions \\(1,0,1\\).

The script is supplied as a reproducibility artifact. Unless a run is recorded separately, its assertions are **not** described as executed or CI-passed.

## 5. Consequence for the BGTD/Bochner comparison

This exact gauge equivalence is useful: the weights change the coordinate representation of the cellular differential but do not change the sheaf cohomology. Any genuinely new effect of BGTD torsion must therefore enter through an additional connection/transport term, a changed inner product/adjoint, or a twisted differential—not through the original weighted restriction system alone.

Keep separate:
- the sheaf differential \\(D_0,D_1\\);
- the sheaf Ricci/curvature expression reported in Example 5.3;
- the BGTD dual connection deviation \\(\\tau_{BGTD}\\);
- Cartan torsion \\(T=D^\\omega e\\).

A Bochner–Weitzenböck identity requires an explicit common coefficient bundle, connection, inner product, and Laplacian convention.

## Epistemic status

- **PROVED (from the stated restrictions):** diagonal gauge equivalence with the constant cellular sheaf; chain identity; cohomology dimensions \\(1,0,1\\).
- **SCRIPT PROVIDED, NOT RUN HERE:** exact matrix construction and rank assertions.
- **OPEN:** reproduce the reported edge-curvature table from the manuscript's exact definition of the parallel-edge set; define a BGTD-induced connection on these stalks; derive the corresponding Bochner–Weitzenböck formula.
