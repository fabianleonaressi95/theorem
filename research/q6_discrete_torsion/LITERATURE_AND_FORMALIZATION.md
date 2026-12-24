# Literature review and formalization plan: Q6 discrete torsion and gauge symmetry

**Scope.** This note distinguishes (i) a cellular cochain defect, (ii) a Cartan torsion 2-form for a discrete coframe and connection, (iii) gauge covariance, (iv) hypercube automorphism equivariance, and (v) cellular-sheaf Forman curvature. These are related structures, not interchangeable names.

## 1. The finite cubical object

Let Q6^(2) be the 2-skeleton of the six-dimensional cube. It has 64 vertices, 192 edges, and 240 square 2-cells. We orient every edge in its positive coordinate direction. A square indexed by x and i<j, with x_i=x_j=0, has oriented boundary
e_i(x)+e_j(x+e_i)-e_i(x+e_j)-e_j(x).

A cochain theta in C^1(Q6^(2);Z^2) has a cellular coboundary d theta in C^2(Q6^(2);Z^2). In the flat trivial-bundle case, the previously audited construction has
(d theta)(x;i,j)=(-i-1,-j-1),
so all 240 square defects are nonzero. This is an exact integer certificate, not by itself a proof that the cochain is a geometric coframe induced by an embedding or a Cartan connection.

## 2. A discrete connection and the plaquette defect

Assign a fibre V_x to each vertex and an invertible transport U_i(x):V_x to V_(x+e_i) to each positively oriented edge. In a common trivialization with fibre V, the current convention takes U_i(x) in G acting on V. For a square based at x, define
[
T_{ij}(x)=
	heta_i(x)+U_i(x)^{-1}cdot	heta_j(x+e_i)
-	heta_j(x)-U_j(x)^{-1}cdot	heta_i(x+e_j).
	ag{2.1}
]
Every term is transported into the base fibre V_x. When U_i=U_j=1, this reduces to the ordinary cellular coboundary formula.

This is a cubical, parallel-transported closure defect. To call it the Cartan torsion 2-form, the model must additionally specify the bundle-valued coframe, the representation of the structure group on the fibre, and how the coframe is evaluated on the two tangent directions of a face. That geometric identification is OPEN in this project.

## 3. Gauge covariance: algebraic theorem

Let g_x in G be a change of frame at each vertex. The edge data transform by
[
	heta'_i(x)=g_xcdot	heta_i(x),qquad
U'_i(x)=g_{x+e_i}U_i(x)g_x^{-1}.
	ag{3.1}
]
For a left action compatible with addition,
[
oxed{T'_{ij}(x)=g_xcdot T_{ij}(x).}
	ag{3.2}
]
Indeed,
[
(U'_i(x))^{-1}=g_xU_i(x)^{-1}g_{x+e_i}^{-1},
]
so the second term in (2.1) becomes
[
g_xU_i(x)^{-1}g_{x+e_i}^{-1}cdot
(g_{x+e_i}cdot	heta_j(x+e_i))
=g_xcdot(U_i(x)^{-1}cdot	heta_j(x+e_i)).
]
The other three terms transform in the same way. Thus the vanishing/nonvanishing of each face torsion is gauge invariant. The Lean file formalizes this identity for an arbitrary group action by additive automorphisms; the integer audit instantiates it for G=SL(2,Z), V=Z^2, and checks every square of Q6^(2).

**Invariant versus non-invariant outputs.** The number of faces with nonzero torsion is gauge invariant. The actual coordinate vectors and the number of distinct coordinate vectors need not be gauge invariant, since different g_x change their components.

## 4. Literature comparison

### 4.1 Discrete differential geometry on meshes

Carole J. Twining and Stephen Marsland, “Discrete differential geometry: The nonplanar quadrilateral mesh,” Physical Review E 85, 066708 (2012), DOI [10.1103/PhysRevE.85.066708](https://doi.org/10.1103/PhysRevE.85.066708).

The paper constructs discrete versions of a Levi-Civita connection, covariant exterior derivative, torsion, and curvature on quadrilateral meshes, and derives discrete Cartan structure equations. Crucially, it explicitly distinguishes tensor-calculus and discrete-exterior-calculus constructions and explains that they are not automatically equivalent after discretization. This supports using a facewise parallel-transport formula, but also requires us not to identify every naive mesh closure defect with the continuum Cartan tensor without specifying the discrete coframe calculus. In particular, their first Cartan structure equation is written as \\(T^\\alpha=de^\\alpha+\\varpi^\\alpha_{\\ \lambda}\\wedge e^\\lambda\\) (Eq. 67), while their discussion distinguishes this DEC torsion from an attempted tensor-calculus discretization.

### 4.2 Group lattices and linear connections

Aristophanes Dimakis and Folkert Müller-Hoissen, “Differential Geometry of Group Lattices,” arXiv:[math-ph/0207014](https://arxiv.org/abs/math-ph/0207014) (2002).

This work develops differential calculi on directed graphs/group lattices, higher-order forms, gauge theory, linear connections, parallel transport, and a geometric interpretation of torsion. It defines torsion of a linear connection by \\(\\Theta=d-\\pi\\circ\\nabla\\) (Eq. 7.5), and the covariant derivative transforms homogeneously under a gauge change (Eq. 6.14 and the sentence following it). Its discussion of biangles, triangles, and quadrangles interprets vanishing torsion as preservation of polygonal closure under transport. It also constructs curvature from plaquette transports and gives a gauge-invariant lattice Yang–Mills action. These are direct precedents for separating the Q6 coframe defect, the connection holonomy, and their gauge laws.

A related paper is Dimakis and Müller-Hoissen, “Riemannian Geometry of Bicovariant Group Lattices,” arXiv:[math-ph/0212054](https://arxiv.org/abs/math-ph/0212054) (2002). It discusses covariance of metric, torsion, and curvature tensors under basis changes, and relates curvature to parallel transport around plaquettes.

### 4.3 The symmetry group of the cube

William Y. C. Chen, “Induced Cycle Structures of the Hyperoctahedral Group,” SIAM Journal on Discrete Mathematics, DOI [10.1137/0406028](https://doi.org/10.1137/0406028).

Chen identifies the hyperoctahedral group B_n as the automorphism group of the graph Q_n, represented by signed permutations, and studies its induced actions on vertices and edges. For n=6,
[
operatorname{Aut}(Q_6)cong (mathbb Z_2)^6times S_6,
qquad |operatorname{Aut}(Q_6)|=2^6,6!=46080.
]
The same group acts on the cubical cells, including square faces. Any claim of full B_6-equivariance must specify both the induced action on cells and a representation on the coefficient fibres.

### 4.4 Cellular sheaf Bochner curvature is a separate invariant

F. M. Guadagnuolo, A. Borgi, D. Thanou, and P. Liò, “A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion,” arXiv:[2610.28455](https://arxiv.org/abs/2610.28455) (2026).

This work defines a sheaf Forman term from the degree-one sheaf Hodge Laplacian and proves a sheaf Bochner theorem under nonnegative curvature. It explicitly notes that sheaf Forman curvature depends on the chosen restriction-map presentation and is not invariant under sheaf isomorphism; it is also independent of ordinary scalar Forman curvature. Therefore the positive vertex weights in the current Burgers audit do not establish positive sheaf curvature. The restriction maps, stalk metrics, adjoints, and degree-one Laplacian must be defined and audited separately.

## 5. A symmetry obstruction to test

The full hypercube automorphism group contains the translation subgroup (Z_2)^6. Under the trivial action on the coefficient fibre, invariance under all translations forces the edge cochain in each coordinate direction to be independent of its base vertex: translations in the other five coordinates move any positively oriented edge of that direction to any other such edge. Hence, for a translation-invariant cochain,
[
	heta_i(x)=a_i
quad	ext{for all }x	ext{ with }x_i=0.
]
Then every square defect is
[
a_i+a_j-a_i-a_j=0.
]
Thus a coframe with nonzero Burgers defect on any square cannot be fully translation invariant with trivial fibre action, and consequently cannot be fully B_6-equivariant in that restricted sense.

This is not a no-go theorem for equivariance with a nontrivial representation rho:B_6 to GL(V). That case requires solving the intertwining equations
[
	heta_{g e}=ho(g)	heta_e
]
together with the connection transformation law. Classifying such representations and the stabilizer of the concrete Q6 data remains OPEN.

## 6. Status ledger

| Claim | Status |
|---|---|
| Flat cochain has nonzero defect on all 240 squares | EXACT_CERTIFICATE |
| Formula (3.2) is gauge covariant for the stated action convention | PROVED in Lean; finite SL(2,Z) instance checked |
| Nonzero-face count is gauge invariant | Follows from (3.2) |
| The present cochain is a Cartan coframe arising from a geometric realization | OPEN |
| Full B6 equivariance with trivial fibre action and nonzero defect | IMPOSSIBLE by the translation argument |
| Classification with nontrivial B6 fibre representations | OPEN |
| Positive sheaf Forman curvature on Q6 | OPEN |
| Physical interpretation as a material dislocation/torsion field | OPEN |

## 7. Reproducibility

- Lean library root: research/q6_discrete_torsion/lean/Q6DiscreteTorsion.lean\n- Lean theorem: research/q6_discrete_torsion/lean/GaugeCovariance.lean
- Lean project: research/q6_discrete_torsion/lean/lakefile.toml and lean-toolchain
- Exact flat cochain audit: scripts/audits/q6_discrete_torsion_global_audit.py
- Exact gauge-covariance audit: scripts/audits/q6_discrete_gauge_covariance_audit.py
- CI: .github/workflows/q6-discrete-torsion-audit.yml

The audit uses exact integer arithmetic throughout. No floating-point approximation is involved.
