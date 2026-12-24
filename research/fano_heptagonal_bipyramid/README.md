# Fano plane, heptagonal bipyramid, and the Q6 quotient

**Status: exact finite combinatorial and sheaf-compatibility audit. Not a curvature proof.**

This note keeps three structures distinct:
1. the Fano plane on the seven nonzero vectors of \(\mathbb F_2^3\);
2. the triangulated heptagonal bipyramid;
3. the 64-state set \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), with a canonical quotient onto \(\mathbb F_2^3\).

## 1. Fano points and lines

Encode \((a,b,c)\in\mathbb F_2^3\) by \(4a+2b+c\in\{0,\ldots,7\}\).
The seven Fano points are the nonzero vectors. For distinct points \(x,y\),
the line through them is \(\{x,y,x+y\}\).

The linear map
\[
T(a,b,c)=(c,a+c,b)
\]
has one orbit on the seven nonzero vectors. This Singer cycle orders the
equatorial vertices. The seven Fano lines in this order are
\(\{p_i,p_{i+1},p_{i+3}\}\), with indices modulo 7.

**Incidence warning:** the seven Fano lines are not the fourteen triangular
faces of the bipyramid. These are different incidence structures on seven
shared labels.

## 2. Bipyramid and scalar sheaf

Take two apices \(N,S\) and a 7-cycle \((p_0,\ldots,p_6)\). Its faces are
\[
(N,p_i,p_{i+1}),\qquad(S,p_i,p_{i+1}).
\]
The exact f-vector is \((9,21,14)\), with Euler characteristic 2.

The rank-one scalar sheaf assigns stalk \(\mathbb R\) to each cell. The
positive vertex weights are \(q_N=q_S=3\) and, in Singer order,
\[
(q_{p_0},\ldots,q_{p_6})=(1,6,11,8,11,6,1).
\]
For a vertex \(u\) in an edge \(e=\{u,v\}\), set
\(\rho_{u,e}=q_v\). For \(e=\{u,v\}\subset t=\{u,v,w\}\), set
\(\rho_{e,t}=q_w\). The two composites from \(u\) to \(t\) both equal
\(q_vq_w\). The tests check this for every vertex-face flag.

## 3. The exact Q6-to-Fano quotient

Write a Q6 state as \((x,y)\), with \(x,y\in\mathbb F_2^3\). Define
\[
\Delta:Q_6\longrightarrow\mathbb F_2^3,\qquad
\Delta(x,y)=x+y.
\]
This is a surjective linear map. Its kernel is the diagonal subspace
\[
\ker\Delta=\{(x,x):x\in\mathbb F_2^3\},
\]
which has dimension 3 and cardinality 8. Every fiber is a coset of this
kernel and therefore has exactly 8 states.

Consequently:
- the zero fiber consists of the 8 diagonal states;
- each of the 7 nonzero quotient vectors is a Fano point and has 8 lifts;
- the 56 non-diagonal Q6 states map onto the 7 Fano points, eight states
  per point.

This quotient also refines the familiar \(1+7+7+49\) partition of Q6.
The zero fiber is \(1+7\): the origin \((0,0)\) and the seven nonzero
diagonal states \((x,x)\). Each nonzero Fano fiber has type \(1+1+6\):
one state on the left coordinate axis \((d,0)\), one on the right axis
\((0,d)\), and six states with both coordinates nonzero. Across all seven
nonzero fibers this gives \(7+7+42\), so altogether
\[
64=(1+7)+(7+7+42)=1+7+7+49.
\]
The tests check these fiber counts individually, not just their totals.

This is the precise sense in which the 64-state set descends to the Fano
point set: first take the 8-element-kernel quotient \(Q_6/\ker\Delta
\cong\mathbb F_2^3\), then remove the zero vector to obtain the seven
Fano points. It is **not** a total map from all 64 states to seven points:
the diagonal kernel is a distinguished exceptional fiber.

### Equivariance and limits

For the diagonal action of \(GL(3,2)\),
\[
g\cdot(x,y)=(gx,gy),
\]
the quotient is equivariant:
\[
\Delta(gx,gy)=g\Delta(x,y).
\]
The map is also invariant under exchanging the two factors, since
\(x+y=y+x\). The audit enumerates all 168 elements of \(GL(3,2)\) and
checks this identity on all 64 states.

The construction is **not** claimed to be equivariant under the independent
product action \(GL(3,2)\times GL(3,2)\), nor to preserve the Hamming
adjacency of the 6-cube. It is a linear quotient of the state space with
the diagonal subgroup action. Any stronger compatibility with the Q6
cubical complex, its sheaf, or its Laplacian requires a separate proof.

## 4. Verification scope

The Python tests check:
- the seven Fano points and seven lines, with every pair on a unique line;
- the Singer orbit and its seven-point coverage;
- the bipyramid f-vector, Euler characteristic, and two-face incidence
  for every edge;
- positivity and path compatibility of the scalar sheaf restrictions;
- the Q6 quotient kernel, all eight-element fibers, and the 8+56 split;
- equivariance under all 168 diagonal \(GL(3,2)\) transformations and
  invariance under factor swap.

They **do not** establish the Bochner--Weitzenböck curvature inequalities
of Example 5.3. To claim that result, the paper's exact curvature operator,
normalizations, and edge-neighbor relation must be transcribed and evaluated
independently. The numerical curvature table must not be inferred from the
weight list alone.

They also do not identify Fano lines with bipyramid faces or prove that
the quotient descends to a map of cubical complexes. Those distinctions
are deliberate.

## Reproduction

From the repository root:

```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/fano_bipyramid_sheaf.py
python research/fano_heptagonal_bipyramid/q6_fano_quotient.py
```


## 5. Cellular-chain compatibility of the Q6 quotient

The quotient is now tested on the 2-skeleta, not only on vertices. Regard
Q6 as the 2-skeleton of the 6-cube with coordinates
(x0,x1,x2,y0,y1,y2), and Q3 as the 2-skeleton of the 3-cube.
Both source directions xi and yi map to target direction i.

For an oriented cubical cell, the chain map uses the induced orientation
sign. If two selected source directions have the same target coordinate,
the cell is degenerate and its image in that degree is zero. Otherwise the
cell maps to the target cell with the corresponding orientation. The
implementation checks, cell by cell, that boundary composed with the map
equals the map composed with boundary in degrees 1 and 2. Thus this is an
exact cellular chain map between the 2-skeleta. It is not claimed to be a
covering map or a homeomorphism.

The finite counts are:
- Q6: 64 vertices, 192 edges, 240 squares;
- Q3: 8 vertices, 12 edges, 6 square faces;
- every target vertex, edge, and square has 8, 16, and 32 source lifts,
  respectively;
- exactly 48 of the 240 Q6 squares collapse, because they use both source
  directions xi,yi for one target coordinate; the other 192 map onto Q3
  squares, 16 lifts per target square.

There is also a chain-level section: include Q3 using the first three
coordinates and set y=0. Its composite with the quotient map is the
identity on every target cell. Consequently the induced map on homology
is surjective in every degree where these chain complexes are defined;
in particular it is surjective on H2. Since the 2-skeleton of the
3-cube is the boundary 2-sphere, its H2 is Z.

For the ordinary unnormalized vertex graph Laplacian, pullback obeys
the exact identity
L_Q6(f composed with Delta) = 2 (L_Q3 f) composed with Delta.
The factor 2 occurs because each of the three target coordinate directions
has two source lifts. This is verified on a nonconstant integer-valued
test function; the formula also follows directly by summing the six
neighbors of each Q6 vertex.

Important limitation: this is not yet an intertwining identity for the
full cellular Hodge Laplacian in degrees 1 and 2, nor for the rank-one
sheaf Laplacians in the bipyramid construction. Those require separate
inner products, restriction maps, and adjoints. No curvature claim from
Bochner-Weitzenbock Example 5.3 follows from this chain map alone.

The new audit is run by the same GitHub Actions workflow and is included
in the unittest discovery command above.


## 6. Exact Laplacian comparison: cubical, Fano, and sheaf levels

The three operators below act on different spaces and must not be conflated.

### 6.1 Cubical graph Laplacian

The vertex map \(\Delta(x,y)=x+y\) is 2-to-1 at the level of coordinate directions: each of the three Q3 directions has two Q6 lifts. For every function \(f:V(Q_3)\to\mathbb R\), pullback satisfies the exact identity
\[
L_{Q_6}(f\circ\Delta)=2(L_{Q_3}f)\circ\Delta.
\]
The audit verifies this as an integer matrix identity, not merely on a sample function. The Q3 graph-Laplacian spectrum is \(0,2,4,6\), with multiplicities \(1,3,3,1\); on the pulled-back subspace the Q6 eigenvalues are doubled.

### 6.2 Fano incidence operator

Let \(B\) be the \(7\times7\) point-line incidence matrix of the Fano plane. Every point lies on three lines and every pair of distinct points lies on exactly one line, hence
\[
BB^{\mathsf T}=2I_7+J_7.
\]
Its exact spectrum is \(9\) (multiplicity 1) and \(2\) (multiplicity 6). This is an incidence Gram operator, not the Q3 cube graph Laplacian. In particular, the seven Fano points are the nonzero quotient vectors; the zero vector remains the exceptional eight-state diagonal fibre. No canonical identification of the Q3 cube edges with Fano lines is asserted.

### 6.3 Cubical Hodge Laplacians: a genuine obstruction

Let \(P_k:C_k(Q_6^{(2)})\to C_k(Q_3^{(2)})\) be the signed cellular chain map already defined. It commutes with the boundary. However, the pushforward does **not** intertwine the standard cubical Hodge Laplacians:
\[
\mathcal L_k^{Q_3}P_k-P_k\mathcal L_k^{Q_6}\ne0.
\]
The exact sparse-matrix audit gives the following residual certificates (all entries are integers):

| degree \(k\) | nonzero entries | maximum absolute entry | Frobenius norm squared |
|---:|---:|---:|---:|
| 0 | 256 | 3 | 768 |
| 1 | 576 | 4 | 3456 |
| 2 | 960 | 4 | 3840 |

Thus the chain-map theorem is valid, but it does not imply Hodge-Laplacian intertwining. Any normalized transfer or weighted inner product that might restore an intertwining relation must be specified and tested separately; none is claimed here.

### 6.4 Degree-zero Laplacian of the bipyramid scalar sheaf

For the rank-one scalar sheaf already specified above, orient each edge \(e=\{u,v\}\) with \(u<v\). Its coboundary row is
\[
(\delta_0 f)(e)=q_u f(v)-q_v f(u),
\]
where \(q\) is the existing positive vertex-weight function. The exact audit finds:
- 9 vertex stalks and 21 edge stalks;
- \(\operatorname{rank}(\delta_0)=8\);
- \(\operatorname{tr}(\delta_0^{\mathsf T}\delta_0)=1646\);
- \(\ker\delta_0=\mathbb R q\), so \(\dim H^0=1\).

This sheaf Laplacian acts on the 9 bipyramid vertex stalks. The Q6 quotient acts on 64 cube vertices and the Fano incidence Gram operator acts on 7 Fano points. There is not yet a cellular map from Q6 to the bipyramid, so no cross-operator intertwining statement between these three spaces is made.

### 6.5 Reproduction

Run the commands **python -m unittest discover -s research/fano_heptagonal_bipyramid -v** and **python research/fano_heptagonal_bipyramid/q6_fano_sheaf_comparison.py**.

The comparison is exact over the integers (and uses rational elimination only for the small sheaf rank check). It establishes the operator identities and obstructions stated here; it does not establish a Bochner--Weitzenböck curvature inequality.


## 6. Cochain pullback versus cellular Hodge Laplacians

The chain map induces a cochain pullback
\[
P_k=\Delta_\#^{\,T}:C^k(Q_3;\mathbb Z)\longrightarrow C^k(Q_6;\mathbb Z).
\]
With the standard orthonormal cubical-cell bases, the audit constructs the
integer boundary matrices and the cellular Hodge operators
\[
\mathcal L_k=d_{k-1}d_{k-1}^{*}+d_k^{*}d_k,
\]
omitting terms outside degrees 0, 1, 2. It checks the cochain identity
\[
d_{Q_6}P_k=P_{k+1}d_{Q_3},\qquad k=0,1,
\]
exactly; both checks pass.

**The corresponding Hodge-Laplacian intertwining does not hold** for these
standard inner products:
\[
\mathcal L^{Q_6}_kP_k\ne P_k\mathcal L^{Q_3}_k
\quad (k=0,1,2).
\]
The exact sparse-integer matrix comparison reports the following numbers
of nonzero entries in the difference and maximum absolute entry:

| Degree | Nonzero entries | Maximum absolute entry |
|---:|---:|---:|
| 0 | 256 | 3 |
| 1 | 576 | 4 |
| 2 | 960 | 4 |

The tests also require a concrete nonzero matrix witness in every degree.
This is not a numerical-roundoff effect. The chain map preserves the
coboundary, but its pullback is not an isometry and does not preserve the
adjoint operators for the standard cell inner products. Therefore the
previous vertex-graph factor-two identity must not be generalized to
higher cellular degrees.

This obstruction is specific to the stated inner products and quotient
pullback. It does not rule out a weighted inner product, a normalized
transfer/averaging operator, or a separately constructed sheaf morphism.
Those would be new constructions and must be defined and audited before
any intertwining or Bochner--Weitzenböck claim is made. The bipyramid scalar
sheaf remains a separate object at this stage.


## 7. T354 — Q6/Q3 split-Hodge transfer

The quotient chain map has a coordinate section (s:Q_3^{(2)}\to Q_6^{(2)}),
given by (y=0). On cochains let (P=p^*) and (R=s^*). Then
(RP=I), so (E=PR) is an idempotent cochain projection and
(C^k(Q_6)=\operatorname{im}P\oplus\ker R).

For every real \(\lambda>0\), equip Q6 cochains with
\[
\langle u,v\rangle_{\lambda}
=\langle Ru,Rv\rangle_{Q_3}
+\lambda\langle(I-E)u,(I-E)v\rangle_{Q_6}.
\]
This is positive definite, makes the two summands orthogonal, and gives
(P^*=R). Since both P and R commute with coboundary, their adjoints
commute in the corresponding direction. Consequently the weighted
cellular Hodge Laplacians satisfy
\[
\mathcal L_k^{Q_6,\lambda}P_k
=P_k\mathcal L_k^{Q_3},\qquad k=0,1,2.
\]

The exact sparse-integer certificate at \(\lambda=1\) checks:
- (R_kP_k=I) and ((P_kR_k)^2=P_kR_k) in all three degrees;
- cochain-map identities for P, R, and E in degrees 0 and 1;
- symmetry of the metric Gram matrices and (G_kP_k=R_k^{\mathsf T});
- the weak-form weighted-adjoint identity in degrees 0 and 1.

The metric has respectively 112, 360, and 372 off-diagonal nonzero entries
in degrees 0, 1, and 2. Thus it is not diagonal in the standard cubical
cell basis. The theorem solves the algebraic transfer problem with a
section-dependent metric; locality, geometric canonicity, and a relation
to the bipyramid sheaf remain open.

Reproduce with:
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_split_hodge_transfer.py

See T354_split_hodge_transfer.md for the proof and precise epistemic labels.


## 8. T355 — exact obstruction to a diagonal metric

T354's adapted Gram matrix is positive definite but non-diagonal. T355
asks whether a positive diagonal Gram matrix in the standard cubical-cell
basis could preserve the same quotient pullback \(P_k\) and section
retraction \(R_k\), i.e. satisfy \(P_k^*=R_k\).

For a diagonal \(G_k=\operatorname{diag}(g_i)\), this condition is
\[
G_kP_k=R_k^{\mathsf T},\qquad
g_i(P_k)_{ij}=(R_k^{\mathsf T})_{ij}.
\]
An exact witness with \((P_k)_{ij}\ne0\) and
\((R_k^{\mathsf T})_{ij}=0\) forces \(g_i=0\), contradicting strict
positivity. The new audit finds such witnesses in degrees 0, 1, and 2,
thereby excluding all positive diagonal metrics for this fixed \((P,R)\)
pair, not merely a tested family of weights.

This is a scoped impossibility theorem: it does not exclude a different
transfer/retraction, non-diagonal positive metrics, or more general local
models with auxiliary degrees of freedom. See
T355_diagonal_metric_obstruction.md and reproduce with
python research/fano_heptagonal_bipyramid/q6_diagonal_metric_obstruction.py.


## 9. T356 — lower bounds for block-local split-Hodge metrics

For a positive block-diagonal Gram matrix \(G_k\) satisfying the fixed
split-adjoint equation \(G_kP_k=R_k^{\mathsf T}\), restrict to one block
\(B\). Since \(G_B\) is invertible, the matrix identity implies equality
of row spaces:
\[
\operatorname{rowspan}(P_k)_B
=\operatorname{rowspan}(R_k^{\mathsf T})_B.
\]
These are coordinate subspaces indexed respectively by target cells
hit by the block and section lifts present in the block. Hence every
target cell hit by \(B\) must have its section lift in \(B\). Since the
section lift belongs to a unique block, every lift in that quotient
fibre must belong to the same block.

Exact fibre sizes therefore force block cardinalities at least 8, 16,
and 32 in cochain degrees 0, 1, and 2. In degree zero, each fibre is
\(\{(q+y,y):y\in\mathbb F_2^3\}\), with pairwise Q6 Hamming distances
2 through 6. Thus a block containing a complete vertex fibre has
diameter 6 and cannot be radius-one local in the Q6 graph.

This is a necessary bound for the fixed pullback/section pair, not a
universal obstruction for alternative transfers or auxiliary-stalk
models. See T356_block_locality_lower_bound.md.



## 10. T357 — fibre-resolved local auxiliary variables

T356 shows that the fixed split-adjoint identity forces complete quotient
fibres into each positive block. T357 retains each source lift as an
explicit auxiliary coordinate rather than compressing a fibre. For a
target cell \(\tau\), its resolved fibre consists of all source cells
\(\sigma\) with \(\Delta_\#\sigma=\pm\tau\).

The exact dimensions are:
- degree 0: 8 target vertices, 8 lifts each, 64 variables;
- degree 1: 12 target edges, 16 lifts each, 192 variables;
- degree 2: 6 target squares, 32 non-degenerate lifts each, 192 variables;
- the remaining 48 source squares are degenerate under the quotient and
  are retained as additional auxiliary variables, giving all 240 squares.

The audit checks that every source edge/square has boundary supported on
its immediate codimension-one faces, that \(\partial^2=0\) on every
source square, and that the quotient is a chain map cell by cell. This is
a genuinely radius-one *resolved* cellular model because it retains the
full Q6 incidence complex. It does not compress the fibre degrees of
freedom or solve the reduced weighted-Hodge problem.

No Q6-to-bipyramid cellular map, Q6/Q3 Hodge intertwining, or
Bochner--Weitzenböck curvature inequality is claimed. See
T357_fibre_resolved_local_model.md and reproduce with
python research/fano_heptagonal_bipyramid/q6_fibre_resolution.py.



## 11. T358 — exact Schur effective operator

Retain the coordinate section \(y=0\) in \(Q_6=Q_3^{(x)}\square Q_3^{(y)}\)
and eliminate the other 56 vertices from the standard graph Laplacian.
The exact rational Schur complement \(S=A-BC^{-1}B^T\) has entries
depending only on Hamming distance:
- diagonal: \(46504/9065\);
- distance 1: \(-37096/27195\);
- distance 2: \(-7304/27195\);
- distance 3: \(-2104/9065\).

It is therefore a weighted complete-graph Laplacian on the eight retained
vertices, not a radius-one \(Q_3\) Laplacian. Its Walsh eigenvalues for
character weights \(0,1,2,3\) are respectively
\(0,64/15,320/49,320/37\), with multiplicities \(1,3,3,1\).
All nonconstant modes are positive. The distance-2 and distance-3
coefficients exhibit the nonlocal interactions induced by exact
elimination of the 56 auxiliary vertices.

The certificate is exact over rational numbers and applies only to the
degree-zero standard graph Laplacian and the chosen coordinate section.
It does not establish a degree-one/two result or a map to the bipyramid.
See T358_schur_effective_operator.md.

The Walsh eigenvalue routine uses the row-action convention: the eigenvalue is the character transform of the Schur matrix row.


## 12. T360 — Cyclic Fano pair and Császár torus

The new exact audit in \`jessen_fano_csaszar.py\` separates the affine action on all eight states, the linear Fano action on the seven nonzero states, and the face-incidence topology.

For indices modulo 7 it defines
\[
A_i=\{i,i+1,i+3\},\qquad B_i=\{i,i+2,i+3\}.
\]
Each family separately is a Fano Steiner triple system. Their union consists of 14 distinct triangles and covers each of the 21 vertex pairs exactly twice. The dihedral generators \(R(i)=i+1\), \(S(i)=-i\) satisfy \(R^7=S^2=1\), \(SRS=R^{-1}\), and \(S(A_i)=B_{-i-3}\).

The audit also checks the \(\mathbb F_8\) realization with \(\alpha^3=\alpha+1\) and multiplication matrix
\[
M=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\]
whose action cycles all seven nonzero field elements.

For the union of the two face families, the exact tests certify: every edge has two incident faces; every vertex link is one 6-cycle; a coherent orientation exists; the 1-skeleton is connected; and \(\chi=7-21+14=0\). Thus the complex is a connected closed orientable genus-one surface, i.e. the combinatorial Császár torus.

This is not a continuous deformation of the heptagonal bipyramid: its f-vector is \((9,21,14)\) and \(\chi=2\), whereas the torus has \((7,21,14)\) and \(\chi=0\). A geometric embedding and a compatible Jessen/Jitterbug operator remain OPEN. See \`T360_cyclic_fano_csaszar.md\`. The tests are discovered by the existing unittest workflow.


## 13. T361 — Operator bridge from F8 states to Fano and Császár faces

The exact coding of the seven nonzero states by powers of \(\alpha\) identifies the state operator \(M(x)=\alpha x\) with the cyclic vertex operator \(R(i)=i+1\). The inversion permutation \(J(x)=x^{-1}\), extended by \(J(0)=0\), identifies with \(S(i)=-i\) on the seven nonzero states.

On the 14 faces, the induced actions are
\[
R(A_i)=A_{i+1},\quad R(B_i)=B_{i+1},\quad
S(A_i)=B_{-i-3},\quad S(B_i)=A_{-i-3}.
\]
The script constructs signed simplicial maps on vertices, edges and faces and checks exact boundary commutation in degrees one and two.

The eight-state/ seven-vertex correspondence has a necessary exception: zero is fixed by \(M\), while the 7-cycle \(R\) has no fixed vertex. There is therefore no equivariant map from all eight states to the seven vertices intertwining these actions. The correct map is the restriction to the seven nonzero states, with zero retained as a separate fixed state. Likewise, inversion is a permutation but not an \(\mathbb F_2\)-linear map, and nonzero translations do not preserve the seven nonzero states.

See \`T361_operator_bridge.md\`; exact tests are in \`test_jessen_fano_csaszar_operators.py\`.


## 14. T363 — Full automorphism group of the cyclic Fano pair

The two Steiner triple systems from T360 have a common labelled vertex set
\(\mathbb Z/7\mathbb Z\):
\[
A_i=\{i,i+1,i+3\},\qquad B_i=\{i,i+2,i+3\}.
\]
The new exhaustive audit enumerates all \(7!=5040\) vertex permutations.
It finds
\[
|\operatorname{Aut}(A)|=|\operatorname{Aut}(B)|=168,
\quad |\operatorname{Aut}(A\cup B)|=42.
\]
Exactly 21 automorphisms preserve A and B separately, and exactly 21
exchange them. The full group is the affine group
\[
\operatorname{Aut}(A\cup B)\cong\operatorname{AGL}(1,7)
\cong C_7\rtimes C_6.
\]
With \(r(i)=i+1\) and \(h(i)=3i\), the exact relation is
\(hrh^{-1}=r^3\); h exchanges the two Fano systems. The order-21
preserving subgroup consists of affine maps with multiplier in
\(\{1,2,4\}\), while multipliers \(\{3,5,6\}\) exchange the systems.
The element-order distribution is 1 element of order 1, 7 of order 2,
14 of order 3, 14 of order 6, and 6 of order 7.

This is the automorphism group of the abstract simplicial complex. It
does not assert that every combinatorial automorphism is realized by a
Euclidean isometry of a chosen embedding. Compatibility with the full
Q6 action remains a separate lifting problem; T363 does not claim that
all 42 automorphisms lift through the quotient.

Reproduce with:
```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_csaszar_automorphism_group.py' -v
python research/fano_heptagonal_bipyramid/csaszar_automorphism_group.py
```


## 15. T363 — Singer cycle explained and certified

The common cyclic permutation \(r(i)=i+1\pmod 7\) is a Singer cycle for each Fano system, under two explicit field coordinatizations. For A use \(\mathbb F_8=\mathbb F_2[\alpha]\), \(\alpha^3=\alpha+1\), with primitive polynomial \(t^3+t+1\). Then \(1+\alpha=\alpha^3\), so the orbit of the line \(\{1,\alpha,\alpha^3\}\) gives \(A_i=\{i,i+1,i+3\}\). For B use \(\mathbb F_8=\mathbb F_2[\beta]\), \(\beta^3=\beta^2+1\), with primitive polynomial \(t^3+t^2+1\). Then \(1+\beta^2=\beta^3\), giving \(B_i=\{i,i+2,i+3\}\).

In the bases \((1,\alpha,\alpha^2)\) and \((1,\beta,\beta^2)\), multiplication by the primitive element is represented by
\[
M_A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\qquad
M_B=\begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix}.
\]
Both matrices have order 7 and one orbit on the seven nonzero vectors. The code and tests now check the full orbit, return to the initial vector after seven steps, and the Fano line relation for every cyclic translate. Thus the common seven-cycle in the Császár pair is not merely an arbitrary cycle: it is the Singer subgroup \(C_7\) in each Fano automorphism group.

The normalizer of a Singer subgroup in \(GL(3,2)\) has order 21, isomorphic to \(C_7\rtimes C_3\). In the combined Császár pair, the full affine group has order 42, \(C_7\rtimes C_6\); the order-21 subgroup preserves A and B separately, while the other coset exchanges them. This is a combinatorial/linear action, not an assertion of Euclidean rotational symmetry or a Q6 lift.


## 16. T365 — Singer-equivariant face-to-line operator

T364 defines a face-to-line correspondence: the north and south faces over
the equatorial edge \(\{p_i,p_{i+1}\}\) both map to the Fano line
\(L_i=\{p_i,p_{i+1},p_{i+3}\}\). T365 writes this as an integral
linear operator
\[
P:\mathbb Z^{14}\to\mathbb Z^7,\qquad P=(I_7\ I_7).
\]
For the Singer rotations on the two face orbits and on the Fano lines,
the exact identity is \(PR_{14}=R_7P\). Pole exchange is invisible:
\(PS=P\).

The operator is surjective over \(\mathbb Z\), with either north or
south face inclusion as an integral section. Its kernel is the free
rank-seven anti-diagonal module generated by
\(e_{N,i}-e_{S,i}\). Thus the 14-dimensional face module is two regular
\(C_7\)-orbits, and P folds them onto one regular orbit, removing exactly
one regular copy. The Gram identities are
\[
PP^{\mathsf T}=2I_7,\qquad
(P^{\mathsf T}P)^2=2P^{\mathsf T}P.
\]
In particular, \(\tfrac12P^{\mathsf T}P\) is the rational orthogonal
projection onto the symmetric north-plus-south subspace.

This is an exact map of free label modules, **not** a simplicial or
cellular chain map: no boundary operator on the Fano-line target module
has been specified. It therefore supplies no Q6-to-bipyramid map and no
Hodge or curvature statement. See T365_singer_face_line_operator.md;
the test is discovered by the existing unittest workflow.
