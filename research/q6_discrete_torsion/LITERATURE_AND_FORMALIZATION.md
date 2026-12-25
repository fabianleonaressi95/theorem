# Literature review and formalization plan: Q6 discrete torsion and gauge symmetry

**Scope.** We distinguish (i) a cellular cochain defect, (ii) Cartan torsion for a discrete coframe and connection, (iii) gauge covariance, (iv) hypercube automorphism equivariance, and (v) cellular-sheaf Forman curvature. These structures are related, but they are not interchangeable.

## 1. The finite cubical object

Let \(Q_6^{(2)}\) be the 2-skeleton of the six-dimensional cube. It has 64 vertices, 192 edges, and 240 square 2-cells. Orient every edge in its positive coordinate direction. A square indexed by \(x\) and \(i<j\), with \(x_i=x_j=0\), has oriented boundary
\[
e_i(x)+e_j(x+e_i)-e_i(x+e_j)-e_j(x).
\]

A cochain \(\theta\in C^1(Q_6^{(2)};\mathbb Z^2)\) has cellular coboundary \(d\theta\in C^2(Q_6^{(2)};\mathbb Z^2)\). The audited flat construction satisfies
\[
(d\theta)(x;i,j)=(-i-1,-j-1),
\]
so all 240 square defects are nonzero. This is an exact integer certificate. It does not by itself prove that the cochain is a geometric coframe induced by an embedding or by a Cartan connection.

## 2. A discrete connection and the plaquette defect

Assign a fibre \(V_x\) to each vertex and an invertible transport \(U_i(x):V_x\to V_{x+e_i}\) to each positive edge. In a common trivialization, take \(U_i(x)\in G\) acting on an additive fibre \(V\). For a square based at \(x\), define
\[
T_{ij}(x)=
\theta_i(x)+U_i(x)^{-1}\cdot\theta_j(x+e_i)
-\theta_j(x)-U_j(x)^{-1}\cdot\theta_i(x+e_j).
\tag{2.1}
\]
Every term is transported into the base fibre \(V_x\). When all transports are the identity, (2.1) reduces to the ordinary cellular coboundary formula.

This is a cubical, parallel-transported closure defect. To identify it with a Cartan torsion 2-form, the model must additionally specify a bundle-valued coframe, the structure-group representation on the coefficient fibre, and the evaluation of the coframe on the two tangent directions of a face. That geometric identification remains **OPEN**.

## 3. Gauge covariance: algebraic theorem

Let \(g_x\in G\) be a change of frame at each vertex. Transform the edge data by
\[
\theta'_i(x)=g_x\cdot\theta_i(x),\qquad
U'_i(x)=g_{x+e_i}U_i(x)g_x^{-1}.
\tag{3.1}
\]
For a left action compatible with addition,
\[
\boxed{T'_{ij}(x)=g_x\cdot T_{ij}(x).}
\tag{3.2}
\]
For example,
\[
(U'_i(x))^{-1}=g_xU_i(x)^{-1}g_{x+e_i}^{-1},
\]
so the second term in (2.1) transforms to
\[
g_xU_i(x)^{-1}g_{x+e_i}^{-1}\cdot
(g_{x+e_i}\cdot\theta_j(x+e_i))
=g_x\cdot(U_i(x)^{-1}\cdot\theta_j(x+e_i)).
\]
The other three terms transform in the same way. Hence the vanishing or nonvanishing of each face defect is gauge invariant.

The Lean development formalizes this identity for an arbitrary group acting additively on a coefficient group. The integer audit instantiates it for \(G=SL(2,\mathbb Z)\), \(V=\mathbb Z^2\), and checks every square of \(Q_6^{(2)}\).

**Invariant versus non-invariant outputs.** The number of faces with nonzero torsion is gauge invariant. The coordinate vectors and the number of distinct coordinate vectors need not be gauge invariant, because local frame changes alter their components.

## 4. Literature comparison

### 4.1 Discrete differential geometry on meshes

Carole J. Twining and Stephen Marsland, “Discrete differential geometry: The nonplanar quadrilateral mesh,” *Physical Review E* 85, 066708 (2012), DOI [10.1103/PhysRevE.85.066708](https://doi.org/10.1103/PhysRevE.85.066708).

The paper constructs discrete versions of a Levi-Civita connection, covariant exterior derivative, torsion, and curvature on quadrilateral meshes, and derives discrete Cartan structure equations. It explicitly distinguishes tensor-calculus and discrete-exterior-calculus constructions and explains that they are not automatically equivalent after discretization. Its DEC first Cartan structure equation is written in the form
\[
\widetilde T^\alpha=d\widetilde e^\alpha+
\widetilde\varpi^\alpha{}_\lambda\wedge\widetilde e^\lambda
\tag{4.1}
\]
(Eq. 67 in the paper). This supports a facewise parallel-transport formalism, while warning against identifying every naive mesh closure defect with continuum Cartan torsion before the discrete coframe calculus is specified.

### 4.2 Group lattices and linear connections

Aristophanes Dimakis and Folkert Müller-Hoissen, “Differential Geometry of Group Lattices,” arXiv:[math-ph/0207014](https://arxiv.org/abs/math-ph/0207014) (2002).

This work develops differential calculi on directed graphs and group lattices, higher-order forms, gauge theory, linear connections, parallel transport, and a geometric interpretation of torsion. It defines torsion of a linear connection by
\[
\Theta(\alpha)=d\alpha-\pi\circ\nabla\alpha
\tag{4.2}
\]
(Eq. 7.5). Its covariant derivative transforms homogeneously under gauge change (Eq. 6.14 and the sentence following it). Its discussion of biangles, triangles, and quadrangles interprets vanishing torsion as preservation of polygonal closure under transport. The paper also constructs curvature from plaquette transports and a gauge-invariant lattice Yang–Mills action. These are direct precedents for separating the Q6 coframe defect, connection holonomy, and their gauge laws.

A related paper is Dimakis and Müller-Hoissen, “Riemannian Geometry of Bicovariant Group Lattices,” arXiv:[math-ph/0212054](https://arxiv.org/abs/math-ph/0212054) (2002). It discusses covariance of metric, torsion, and curvature tensors under basis changes, and relates curvature to parallel transport around plaquettes.

### 4.3 The symmetry group of the cube

William Y. C. Chen, “Induced Cycle Structures of the Hyperoctahedral Group,” *SIAM Journal on Discrete Mathematics*, DOI [10.1137/0406028](https://doi.org/10.1137/0406028).

Chen identifies the hyperoctahedral group \(B_n\) as the automorphism group of the graph \(Q_n\), represented by signed permutations, and studies its induced actions on vertices and edges. In dimension six,
\[
\operatorname{Aut}(Q_6)\cong(\mathbb Z_2)^6\rtimes S_6,
\qquad
|\operatorname{Aut}(Q_6)|=2^6\,6!=46080.
\]
The same group acts on the cubical cells, including square faces. A full \(B_6\)-equivariance claim must specify both the induced action on cells and a representation on coefficient fibres.

### 4.4 Cellular sheaf Bochner curvature is a separate invariant

F. M. Guadagnuolo, A. Borgi, D. Thanou, and P. Liò, “A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion,” arXiv:[2610.28455](https://arxiv.org/abs/2610.28455) (2026).

This work defines a sheaf Forman term from the degree-one sheaf Hodge Laplacian and proves a sheaf Bochner theorem under nonnegative curvature. It explicitly states that sheaf Forman curvature depends on the chosen restriction-map presentation and is not invariant under sheaf isomorphism; it is also independent of ordinary scalar Forman curvature.

Its Example 5.3 is precisely the bipyramid over a heptagon. It uses
\[
(q_{v_0},\ldots,q_{v_6})=(1,6,11,8,11,6,1),
\qquad q_A=q_B=3,
\]
and obtains the degree-one sheaf Forman curvature
\[
\operatorname{Ric}_{\mathcal F}(e)=
q_u^2+q_v^2+q_{z_1}^2+q_{z_2}^2
-\sum_{\widetilde e\parallel e}q_xq_y.
\tag{4.3}
\]
That is a sheaf-Laplacian curvature, not Cartan torsion. Therefore the positive Fibonacci test weights in the Q6 Burgers audit do not establish positive sheaf curvature. To transfer the Example 5.3 method, one must define Q6 stalks, restriction maps, stalk metrics, adjoints, and the degree-one sheaf Hodge Laplacian, then compute its Forman term separately.

## 5. A symmetry obstruction

The full hypercube automorphism group contains the translation subgroup \((\mathbb Z_2)^6\). Suppose this subgroup acts trivially on the coefficient fibre. Invariance under translations in every coordinate transverse to an edge direction forces \(\theta_i(x)\) to be independent of the base vertex whenever \(x_i=0\). Thus \(\theta_i(x)=a_i\), and every flat square defect is
\[
a_i+a_j-a_i-a_j=0.
\]
Consequently, a cochain with nonzero flat square defect cannot be invariant under the full translation subgroup with trivial fibre action, and hence cannot be fully \(B_6\)-equivariant in that restricted sense.

This is not a no-go theorem for equivariance with a nontrivial representation \(\rho:B_6\to GL(V)\). That case requires solving the intertwining equations
\[
\theta_{g e}=\rho(g)\theta_e
\]
together with the connection transformation law. Classifying such representations and the stabilizer of the concrete Q6 data remains **OPEN**.

### 5.1 A rank-two no-go theorem for the whole \(B_6\)-equivariant cochain space

The double-partition classification above yields
\[
\dim V_{(\lambda^+,\lambda^-)}
=\binom{6}{m}f^{\lambda^+}f^{\lambda^-},
\quad m=|\lambda^+|.
\]
Using the hook-length formula, the complete irreducible dimension lists
for \(m=0,\ldots,6\) are
\[
(1,5,9,10,16),\ (6,24,30,36),\ (15,30,45),\
(20,40,80),\ (15,30,45),\ (6,24,30,36),\
(1,5,9,10,16).
\]
In particular, \(B_6\) has no two-dimensional irreducible representation.
Maschke's theorem therefore implies that every two-dimensional rational
representation is a direct sum of two one-dimensional characters.

The abelianization gives the four characters
\[
\chi_{\alpha,\beta}(b,\sigma)
=(-1)^{\alpha\,\operatorname{parity}(b)+
\beta\,\operatorname{sgn}(\sigma)},\qquad
\alpha,\beta\in\{0,1\}.
\]
The stabilizer of an unoriented coordinate edge contains the transverse
\(S_5\), which preserves its orientation, and the flip of the edge axis,
which reverses its orientation. A nonzero equivariant edge value must
therefore be fixed by transverse transpositions and negated by the axial
flip. Of the four characters, only the total sign-flip character
\(\varepsilon=\chi_{1,0}\) meets both conditions.

Since \(B_6\) acts transitively on positive coordinate edges, every
equivariant 1-cochain in rank two is consequently of the form
\[
\theta_i(x)=(-1)^{\operatorname{wt}(x)}v
\]
for a fixed vector \(v\) in the \(\varepsilon\)-isotypic subspace.
Its square coboundary vanishes on every face by direct cancellation.
Thus **every \(B_6\)-equivariant rank-two edge cochain is closed**.
This excludes nonzero Burgers torsion for all rank-two coefficient
representations, not only for the specific cochain used in the audit.

The final cancellation is formalized by the Lean lemma
alternatingCochain_squareDefect_zero. The finite hook-length,
character/stabilizer, and 240-face checks are in
scripts/audits/q6_b6_equivariant_cochain_no_torsion.py.

This conclusion is specific to coefficient rank two and the full \(B_6\)
action. It does not exclude higher-rank fibres or proper subgroups.

### 5.2 Minimal rank-five example

The rank-two obstruction is sharp. Let
\[
\Lambda=A_5=\{z\in\mathbb Z^6:\sum_i z_i=0\},\qquad
v_i=6e_i-\mathbf 1.
\]
Let \(B_6=(\mathbb Z_2)^6\rtimes S_6\) act on \(\Lambda\) by
\[
\rho(b,\sigma)=(-1)^{\operatorname{wt}(b)}P_\sigma.
\]
For \(x_i=0\), define
\[
\theta_i(x)=(-1)^{\operatorname{wt}(x)}v_i,
\]
and take the identity link connection \(U_i(x)=I\). The signed edge action
then gives \(\theta(g e)=\rho(g)\theta(e)\). The exact audit verifies this
on every positive edge for the six coordinate flips and five adjacent
transpositions, which generate \(B_6\).

For every square,
\[
T_{ij}(x)=2(-1)^{\operatorname{wt}(x)}(v_i-v_j)
=12(-1)^{\operatorname{wt}(x)}(e_i-e_j)\ne0.
\]
All 240 faces have nonzero defect; 30 distinct Burgers vectors occur.
The link holonomy is nevertheless the identity, so this is a flat-link,
nonzero-coframe-defect example. The weighted Fibonacci energy is exactly
\(1\,628\,640\).

Since the irreducible dimension list contains no dimensions 2, 3, or 4,
no rational representation of total dimension below five can support
nonzero full-\(B_6\)-equivariant square torsion. The twisted standard
representation \(V_{(\varnothing,(5,1))}\) has dimension five and realizes
the construction. Thus the minimum possible coefficient rank is exactly
five.

The explicit construction and all generator/edge checks are in
scripts/audits/q6_b6_rank5_equivariant_torsion.py. The generic Lean lemma
directionAlternatingCochain_squareDefect formalizes its square-defect
identity once the sign-flip law is supplied.

## 6. Status ledger

| Claim | Status |
|---|---|
| Flat cochain has nonzero defect on all 240 squares | EXACT_CERTIFICATE |
| Formula (3.2) is gauge covariant for the stated action convention | Lean formalization; CI status tracked separately |
| Nonzero-face count is gauge invariant | Follows from (3.2) |
| The present cochain is a Cartan coframe arising from a geometric realization | OPEN |
| Full \(B_6\) equivariance with trivial fibre action and nonzero flat defect | IMPOSSIBLE by the translation argument |
| Every B6-equivariant rank-two 1-cochain is closed | PROVED from the double-partition classification and edge stabilizer; final cancellation formalized in Lean |\n| Minimum rank for nonzero full-B6-equivariant square torsion is five | EXACT_CERTIFICATE plus representation-theoretic proof; rank-five example checked on all generator-edge pairs |\n| Rank-five cochain is B6-equivariant and has nonzero torsion on all 240 faces | EXACT_CERTIFICATE; generic defect identity formalized in Lean |\n| Higher-rank B6 representations and equivariant torsion cochains | OPEN |
| Positive sheaf Forman curvature on Q6 | OPEN |
| Physical interpretation as a material dislocation/torsion field | OPEN |

## 7. Reproducibility

- Lean library root: research/q6_discrete_torsion/lean/Q6DiscreteTorsion.lean
- Lean theorem: research/q6_discrete_torsion/lean/Q6DiscreteTorsion/GaugeCovariance.lean
- Lean project: research/q6_discrete_torsion/lean/lakefile.toml and lean-toolchain
- Exact flat cochain audit: scripts/audits/q6_discrete_torsion_global_audit.py
- Exact gauge/holonomy audit: scripts/audits/q6_discrete_gauge_covariance_audit.py\n- B6 intertwiner obstruction: scripts/audits/q6_b6_intertwiner_obstruction_audit.py\n- Rank-two B6 no-torsion classification: scripts/audits/q6_b6_equivariant_cochain_no_torsion.py\n- Minimal rank-five B6-equivariant torsion: scripts/audits/q6_b6_rank5_equivariant_torsion.py
- CI: .github/workflows/q6-discrete-torsion-audit.yml

All finite audits use exact integer arithmetic; no floating-point approximation is involved.
