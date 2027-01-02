# GEOM-NARESSI-06S — Fano-equivariant family of nontrivial Z2 defects on 64 states

## Purpose

06R proved that the full channelwise Fano group does not preserve the ordinary cubical Q6 adjacency. We now replace the cubical 1-skeleton with a Fano-compatible incidence complex on the same 64 states and construct a canonical **family** of nontrivial Z2 defects. The full Fano group acts on the family, rather than fixing one selected defect.

## 1. The 64-state incidence complex

Write
\[
V=\mathbb F_2^3\oplus\mathbb F_2^3,
\qquad |V|=64.
\]
Each channel has eight states. In each channel use the complete graph K8, so the product 1-skeleton has:
\[
|V_1|=64,\qquad |E_1|=8\binom82+8\binom82=448.
\]

A triple of distinct nonzero vectors \(a,b,c\in\mathbb F_2^3\) is a Fano line precisely when \(a+b+c=0\). There are seven such triples. The remaining 49 triples are independent (non-Fano) triples.

Fix one Fano line \(L\) in the left channel. Attach 2-cells as follows:

1. In each left-channel fibre, attach a non-Fano triangle \(T\) iff its number of edges in common with \(L\) is even. There are 34 retained triangles and 15 omitted triangles per fibre.
2. In each right-channel fibre, attach all 49 non-Fano triangles.
3. Attach every product square \(e_L\times e_R\), one for each pair of channel edges. There are \(28^2=784\) such squares.

Thus
\[
N_2=8\cdot34+8\cdot49+784=1448.
\]

The omitted 2-cells are exactly those with odd curvature for the chosen defect cochain. The seven Fano-line triangles are not attached in either channel.

## 2. Defect cochain and holonomy

For the selected left Fano line \(L=\{a,b,c\}\), define a \(\mathbb Z_2\)-valued 1-cochain \(\eta_L\) by assigning value 1 to the three edges
\[
\{a,b\},\quad\{a,c\},\quad\{b,c\}
\]
in every right-channel fibre, and 0 to all other edges.

Equivalently, the three selected edge transports are negative. The selected triangular loop has
\[
\langle\eta_L,\partial[a,b,c]\rangle=1\pmod2,
\qquad W(\partial L)=(-1)^1=-1.
\]

Every retained left triangle has even intersection with the three defect edges by construction, hence zero curvature. Right triangles have no defect edges. Each product square contains a left edge twice, once in each right endpoint fibre, so its total defect parity is zero. Therefore the connection is flat on every attached 2-cell.

## 3. Exact homology certificate

The dependency-free Python audit constructs the full boundary matrices over \(\mathbb F_2\) using bit-packed integer columns. It verifies:
\[
\operatorname{rank}D_1=63,
\qquad
\operatorname{rank}D_2=382.
\]
Consequently
\[
\dim H_1(K_L;\mathbb F_2)
=448-63-382=3.
\]

Let \(\ell_L\) be the selected Fano triangle loop in one fixed right fibre. Adding its boundary column increases the 2-boundary rank:
\[
\operatorname{rank}(D_2\mid\ell_L)=383.
\]
So \(\ell_L\) is not a 2-boundary. Its Wilson holonomy is exactly -1. This is an **EXACT_CERTIFICATE**, not a numerical approximation.

## 4. Fano equivariance: a family, not a fixed defect

The group \(GL(3,2)\) acts on the eight points of each channel and transitively permutes the seven Fano lines. For \(g=(g_L,g_R)\in GL(3,2)\times GL(3,2)\),
\[
g\cdot(K_L,\eta_L)=(K_{g_LL},\eta_{g_LL}).
\]
The right-channel action simply permutes the eight copies of the left fibre. The construction rule depends only on incidence with the selected Fano line, so it is preserved by the action.

There are seven defects in the left channel and, after channel exchange, seven in the right channel: a canonical orbit of 14 defect models. The stabilizer of a chosen line in \(GL(3,2)\) has order \(168/7=24\). The full group does not fix an individual member; it permutes the family.

This distinction is important. We have constructed a Fano-equivariant **defect family**, not a single globally invariant cochain. It resolves the symmetry obstruction of 06R without falsely asserting that the standard cubical Q6 edges are Fano-invariant.

## 5. Relation to 06Q and Spin^c

- 06Q: one negative edge on the cubical Q6 graph, five non-flat squares removed, one nontrivial Wilson loop.
- 06S: three negative edges on a Fano line in each parallel channel fibre, an incidence-defined family of removed triangles, and a nontrivial Fano-loop holonomy.

Both produce a nontrivial \(\mathbb Z_2\) local system, but their cell complexes differ. The 06Q Spin^c determinant character \(-1\) remains a candidate algebraic match; no intertwiner from the new 06S local system to the Majorana/Spin^c representation is claimed yet.

## Epistemic status

- **PROVED:** Fano-line orbit has seven members per channel; the construction rule is equivariant under \(GL(3,2)\times GL(3,2)\) and channel exchange.
- **EXACT_CERTIFICATE:** 64 vertices, 448 edges, 1448 retained 2-cells, ranks 63 and 382, \(\dim H_1=3\), selected loop not a 2-boundary, retained-face curvature zero and Wilson sign -1.
- **OPEN:** identify a canonical representation of the 3-dimensional homology space and the action of the Fano-line stabilizer on it.
- **OPEN:** construct a chain-level or cohomological intertwiner from this Fano-equivariant family to the Q6 CSS logical fibre and six-Majorana Spin^c action.
- **OPEN:** determine whether the 06S complex is the appropriate discrete model for the geometric Naressi/Möbiuson construction, rather than only a finite incidence model.

## Reproducibility

Run:
\
`python scripts/audit_geom_naressi_06s_fano_equivariant_z2.py`
