# Q6 with the constant A5 cellular sheaf

**Exact status:** the cellular incidence ranks, cohomology dimensions, and
rank-five cochain energy below are certified by
scripts/audits/q6_a5_constant_cellular_sheaf_audit.py.

**Open:** no continuous Cartan coframe has been constructed. The discrete
cellular Forman curvature, however, is computed exactly below.

## 1. The sheaf

Let \(X=Q_6^{(2)}\) be the 2-skeleton of the six-dimensional cube. Its cells
are the 64 vertices, 192 positively oriented edges, and 240 square faces.

Take the \(A_5\) root lattice
\[
\Lambda=A_5=\{z\in\mathbb Z^6:\sum_{r=0}^{5}z_r=0\}.
\]
It has rank five. In the basis
\(\alpha_r=e_r-e_5\), \(0\le r\le4\), its Gram matrix is
\[
G_{A_5}=I_5+J_5,
\]
where \(J_5\) is the all-ones matrix. This is positive definite.

Define the **constant cellular sheaf** \(\mathcal F_{A_5}\) by
\[
\mathcal F_{A_5}(\sigma)=\Lambda
\quad\text{for every cell }\sigma\in X,
\qquad
\mathcal F_{\sigma\le\tau}=\operatorname{id}_\Lambda
\quad(\sigma\le\tau).
\]
Functoriality is immediate because every restriction is the identity:
\(\mathcal F_{\rho\le\tau}=
\mathcal F_{\sigma\le\tau}\mathcal F_{\rho\le\sigma}\).

The hyperoctahedral action lifts to this sheaf: put the rank-five
representation
\[
\rho(b,\sigma)=(-1)^{\operatorname{wt}(b)}P_\sigma|_{A_5}
\]
on every stalk. Since every restriction is the identity, it intertwines
the same \(\rho(g)\) on source and target stalks. Thus
\(\mathcal F_{A_5}\) is a \(B_6\)-equivariant cellular sheaf, and the
rank-five edge cochain in Section 3 is a \(B_6\)-equivariant section of
its degree-one cochain space.

Over \(\mathbb R\), use \(\Lambda_\mathbb R=\Lambda\otimes\mathbb R\) with
the \(A_5\) metric. The sheaf coboundaries are exactly the cubical
incidence coboundaries tensored with \(I_5\):
\[
\delta^0_{\mathcal F} = D_0\otimes I_5,\qquad
\delta^1_{\mathcal F} = D_1\otimes I_5.
\]

This is a genuine cellular sheaf, not merely a list of unrelated edge
fibres. It is also flat in the elementary transport sense: every
restriction/transport is the identity.

## 2. Cohomology and Hodge ranks

The scalar incidence matrices have dimensions
\[
D_0:\mathbb Z^{64}\to\mathbb Z^{192},\qquad
D_1:\mathbb Z^{192}\to\mathbb Z^{240}.
\]
The audit checks \(D_1D_0=0\) on all 240 square boundaries. It certifies
\[
\operatorname{rank}D_0=63,\qquad
\operatorname{rank}D_1=129.
\]
For the rank certificates, Gaussian elimination is performed over
\(\mathbb F_{1000003}\). The modular ranks give lower bounds over
\(\mathbb Q\); connectedness and \(D_1D_0=0\) give the matching upper
bounds. A further modular rank check gives
\[
\operatorname{rank}
\begin{pmatrix}D_1\\D_0^\mathsf T\end{pmatrix}=192,
\]
so the degree-one Hodge Laplacian has zero kernel.

Tensoring with the five-dimensional fibre gives
\[
\dim C^0=320,\quad \dim C^1=960,\quad \dim C^2=1200,
\]
and
\[
\boxed{\dim H^0(X;\mathcal F_{A_5})=5,\quad
\dim H^1(X;\mathcal F_{A_5})=0,\quad
\dim H^2(X;\mathcal F_{A_5})=555.}
\]
The corresponding Hodge Laplacian ranks and nullities are
\[
\begin{array}{c|r|r|r}
\text{degree}&\text{dimension}&\text{rank}&\text{kernel dimension}\\\hline
0&320&315&5\\
1&960&960&0\\
2&1200&645&555
\end{array}
\]
The \(A_5\) metric changes adjoints and numerical eigenvalues, but not
these ranks or kernels: it is positive definite and is the same at every
cell.

The cohomology statement is consistent with the known topology of the
cubical 2-skeleton: \(H^1=0\) and \(H^2\cong\mathbb Z^{111}\) before
tensoring with the rank-five constant coefficient lattice. In particular,
the nonzero 2-cohomology is not torsion.

## 3. The B6-equivariant cochain is a section of C1, not a restriction map

Retain the rank-five construction
\[
v_i=6e_i-\mathbf1\in A_5,\qquad
\theta_i(x)=(-1)^{\operatorname{wt}(x)}v_i
\quad(x_i=0).
\]
It defines an element
\[
\theta\in C^1(X;\mathcal F_{A_5}).
\]
The cellular coboundary on a square \((x;i,j)\) is
\[
\begin{aligned}
(\delta^1_{\mathcal F}\theta)_{ij}(x)
={}&\theta_i(x)+\theta_j(x+e_i)\\
&-\theta_i(x+e_j)-\theta_j(x)\\
={}&12(-1)^{\operatorname{wt}(x)}(e_i-e_j).
\end{aligned}
\]
Every one of the 240 square values is nonzero. Its \(A_5\)-norm squared
is 288, so
\[
\|\delta^1_{\mathcal F}\theta\|^2=240\cdot288=69120.
\]
The cochain norm is \(\|\theta\|^2=192\cdot30=5760\). With the previous
positive Fibonacci face weight
\(q_f=\sum_{v\le f}F_{\operatorname{wt}(v)+2}\), the audit gives
\[
\sum_fq_f=5655,\qquad
\sum_fq_f\|(\delta^1_{\mathcal F}\theta)(f)\|^2=1628640.
\]

The distinction matters: \(\theta\) is a 1-cochain (a section of the
direct sum of edge stalks). It is **not** one of the sheaf restriction
maps. Its nonzero coboundary is a closure defect of that cochain. The
constant sheaf itself remains flat.

This also makes the Hodge statement transparent. Since
\(H^1(X;\mathcal F_{A_5})=0\), the degree-one Hodge Laplacian is positive
definite, and this particular nonclosed cochain has positive
\(\|\delta^1\theta\|^2\).

## 4. Relation to the cellular Bochner–Weitzenböck paper

Guadagnuolo, Borgi, Thanou and Liò, *A Bochner–Weitzenböck Decomposition
for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*,
arXiv:2610.28455 (2026), decompose a cellular sheaf Hodge Laplacian into
a positive-semidefinite Bochner part and a block-diagonal Forman term.
The construction below uses their Definition 3.1.

For the degree-one Hodge sheaf Laplacian
\[
H_1^{\mathcal F}=\delta^0_{\mathcal F}(\delta^0_{\mathcal F})^*
+(\delta^1_{\mathcal F})^*\delta^1_{\mathcal F},
\]
every off-diagonal block is a scalar multiple of \(I_5\). The exact
incidence audit finds, for every edge \(e\),
\[
(H_1^{\mathcal F})_{ee}=7I_5,\qquad
\sum_{e'\ne e}|(H_1^{\mathcal F})_{ee'}|=5I_5.
\]
Indeed, each edge has 2 lower neighbours, 5 upper cofaces, 10 transverse
neighbours (both lower and upper adjacent), and 5 parallel neighbours
(exactly one of lower/upper adjacent). The off-diagonal Hodge blocks are
\(-I_5\) precisely on those five parallel neighbours and zero otherwise.

By Definition 3.1 of the paper, the block Bochner–Weitzenböck decomposition
therefore gives
\[
(B_1^{\mathcal F})_{ee}=5I_5,\quad
(B_1^{\mathcal F})_{ee'}=(H_1^{\mathcal F})_{ee'}\ (e\ne e'),
\qquad
\boxed{(F_1^{\mathcal F})_{ee}=2I_5.}
\]
The Bochner part is a symmetric diagonally dominant block matrix with
nonpositive off-diagonal blocks, hence positive semidefinite. More
specifically, its edge-adjacency graph splits into six disjoint copies of
the 5-cube: for an edge \((x,i)\), its five Bochner neighbours are exactly
\((x\oplus e_j,i)\), \(j\ne i\). Thus
\[
B_1^{\mathcal F}\cong
\bigoplus_{i=0}^{5} L(Q_5)\otimes I_5,\qquad
H_1^{\mathcal F}=B_1^{\mathcal F}+2I_{960}.
\]
The Fourier spectrum of the 5-cube Laplacian is \(2k\) with multiplicity
\(\binom5k\). Consequently the exact spectrum is
\[
\operatorname{Spec}(H_1^{\mathcal F})
=\{2,4,6,8,10,12\},
\quad
m(2+2k)=30\binom5k.
\]
In particular, the degree-one Hodge spectral gap is exactly 2. The Forman
term is strictly positive definite on every edge stalk. This is a genuine
sheaf Forman curvature result for this cellular sheaf, not a consequence
of the positive cochain energy.

The paper's bipyramid Example 5.3 is not being transplanted to Q6.
Its manifold-specific cohomology theorem is not invoked:
\(Q_6^{(2)}\) is not a combinatorial 2-manifold. No Riemannian Ricci
curvature or continuous Cartan torsion is claimed.

The next exact task is to study whether this positive Forman profile is
stable under \(B_6\)-equivariant changes of sheaf presentation, and to
relate the sheaf's local curvature blocks to the independent cochain
defect without conflating the two.

## 5. Reproduction

Run:

    python3 scripts/audits/q6_a5_constant_cellular_sheaf_audit.py

The script uses only the Python standard library and checks all counts,
chain identities, modular rank certificates, the full degree-one Hodge
rank, all 240 torsion values, and the exact weighted energies.
