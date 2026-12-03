# RGS/Q6 two-sheeted structures: NCG, geometric throat, and branched covers

**Status:** research dossier; no new physical theorem claimed  
**Epistemic status:** literature facts are cited; the RGS/Q6 constructions below are proposed definitions or open problems.  
**Scope:** distinguish three mathematically different meanings of “two sheets” before identifying the Anti-Twin sector with any spacetime geometry.

## 1. Executive conclusion

The phrase *two-sheeted* is not a unique mathematical construction. At least three structures must be kept separate:

1. **Discrete two-copy system:** a pair of copies of the Q6 cell complex, with or without explicitly added inter-sheet edges.
2. **Almost-commutative / Lorentzian spectral geometry:** a spacetime manifold combined with a finite two-point algebra and a finite Dirac operator. The finite Dirac operator couples the sheets and can induce causal relations between them.
3. **Branched double cover or wormhole geometry:** a global topological/geometric construction with branch locus or a throat and matching/regularity conditions. Neither follows from merely duplicating Q6.

The proposed RGS names are:
- `RGS_TWO_SHEET_NCG`
- `RGS_TWO_SHEET_WORMHOLE`
- `RGS_BRANCHING_BRIDGE`

They are separate model families. A bridge between them is an open research problem, not an identity.

## 2. Established literature

### 2.1 Lorentzian noncommutative two-sheeted spacetime

Nicolas Franco and Michał Eckstein, “Causality in noncommutative two-sheeted space-times,” *Journal of Geometry and Physics* **96** (2015), 42–58, DOI: [10.1016/j.geomphys.2015.05.008](https://doi.org/10.1016/j.geomphys.2015.05.008), arXiv:[1502.04683](https://arxiv.org/abs/1502.04683).

The paper studies causal structure using Lorentzian spectral triples. It establishes, under its stated hypotheses, causal relations between the two sheets for 2- and 4-dimensional globally hyperbolic spin manifolds, and discusses a point-dependent inter-sheet distance arising from fluctuations of the Dirac operator. This is a peer-reviewed mathematical result about a specific NCG model; it is **not** a proof of a traversable wormhole and does not identify the sheets with RGS/PSU/Anti-Twin.

The standard finite data used in this two-point example are:
[
\mathcal A_F=\mathbb C\oplus\mathbb C,\qquad
\mathcal H_F=\mathbb C^2,\qquad
D_F=\begin{pmatrix}0&m\\m^*&0\end{pmatrix}.
]
The pure-state space has two components, conventionally written (M\sqcup M). The off-diagonal finite Dirac operator supplies the inter-sheet coupling. In the model analysed by Franco–Eckstein, the causal condition involves a lower bound on proper time of the form (\tau(\gamma)\geq \pi/(2|m|)), with conventions and hypotheses as in the paper.

The almost-commutative product is schematically
[
\mathcal A=C^\infty(M)\otimes\mathcal A_F,\quad
\mathcal H=L^2(S(M))\otimes\mathcal H_F,\quad
D=D_M\otimes 1+\gamma^5\otimes D_F.
]
This is a useful reference architecture for a finite internal two-state sector, not a direct recipe for a Q6 Lorentzian limit.

### 2.2 Branched covers

A branched double cover is a map between topological spaces/manifolds that is locally a covering away from a branch locus and has special local structure at that locus. It is not the same as a disjoint union (X\sqcup X), nor is it automatically a wormhole. Any RGS use of branching must specify the base, total space, branch locus, local model, and monodromy.

### 2.3 Wormhole / throat geometries

A two-ended wormhole model requires more than two labels or two copies. It needs a global geometric construction: two regions, a throat or gluing hypersurface, regularity/matching conditions, and field equations or constraints controlling the geometry. Traversability is a further dynamical/causal property and cannot be inferred from a diagram or from a two-sheeted label.

## 3. Precise discrete starting point for Q6

Let (Q_6) denote the 6-dimensional hypercube graph, with:
- 64 vertices;
- 192 edges;
- degree 6 at every vertex.

Let (C_*(Q_6)) denote the chosen cubical chain complex when higher-dimensional faces are included. Keep graph and cubical-complex data distinct.

Define the **disjoint two-copy graph**
[
G_{\sqcup}=Q_6\sqcup Q_6.
]
It has 128 vertices, 384 within-sheet edges, and no inter-sheet edges. Its two components are disconnected.

If one instead adds a matched inter-sheet edge for every vertex, the resulting graph is the Cartesian product graph
[
G_{\square}=Q_6\square K_2,
]
with 128 vertices, (384+64=448) edges, and degree 7 at every vertex. These are different objects. The notation (Q_6\times\mathbb Z_2) must therefore be accompanied by an explicit statement of whether it means a product of vertex sets, a disjoint union, or a graph Cartesian product.

For the NCG-inspired finite sector, define the two-sheet Hilbert space
[
\mathcal H_F=\mathbb C^2
]
and the Hermitian coupling operator
[
D_F(m)=\begin{pmatrix}0&m\\\bar m&0\end{pmatrix}.
]
For (m\neq0), its eigenvalues are (\pm |m|); for (m=0), the sheets decouple. This elementary spectral fact is a valid finite-dimensional certificate. It does not by itself establish Lorentzian causality, a continuum metric, or a wormhole throat.

A Q6 lift can be explored as
[
\mathcal H=\ell^2(V(Q_6))\otimes\mathbb C^2,
\qquad
D_{\mathrm{toy}}=D_{Q_6}\otimes I_2+I_{64}\otimes D_F(m),
]
where (D_{Q_6}) must be explicitly chosen (adjacency, incidence/Hodge–Dirac, or another operator). This is a toy spectral model. It should not be called a Lorentzian spectral triple until the algebra representation, grading/reality data as required, commutator boundedness, and Lorentzian causal structure have been specified and checked.

## 4. Three RGS model tracks

### Track A — `RGS_TWO_SHEET_NCG`

**Definition candidate:** an internal two-state degree of freedom over the Q6/RGS discrete base, represented by a finite algebra and a Hermitian off-diagonal coupling.

Minimum specification:
1. finite algebra (A_F=\mathbb C\oplus\mathbb C);
2. representation on (\mathbb C^2);
3. finite operator (D_F(m));
4. a declared Q6 operator (D_{Q_6});
5. product operator and domain;
6. an explicit candidate continuum/Dirac limit, if claimed.

**Falsifiable checks:**
- (D_F=D_F^\dagger);
- spectrum (\{+|m|,-|m|\});
- decoupling at (m=0);
- inter-sheet terms vanish continuously as (m\to0);
- invariance/covariance under the declared Q6 symmetry action;
- no claimed causal relation until a Lorentzian order/distance construction is provided.

**Status:** finite two-state algebra and its spectrum are elementary exact facts; the RGS/Q6 spectral triple and its Lorentzian limit remain **CANDIDATE/OPEN**.

### Track B — `RGS_TWO_SHEET_WORMHOLE`

**Definition candidate:** two geometric regions (M_+) and (M_-), each with coframe and independent connection, joined across a throat Σ.

Use first-order variables:
[
e^a_{\pm},\qquad \omega^a{}_{b,\pm},
\]
with
[
T^a_{\pm}=de^a_{\pm}+\omega^a{}_{b,\pm}\wedge e^b_{\pm},\qquad
R^a{}_{b,\pm}=d\omega^a{}_{b,\pm}
+\omega^a{}_{c,\pm}\wedge\omega^c{}_{b,\pm}.
]
Do not impose Levi-Civita compatibility by definition. If metric compatibility or a particular connection class is needed, state it as an additional assumption.

Required items:
1. topology and differentiable structure of each region;
2. throat Σ and gluing map;
3. induced coframe/connection data on both sides;
4. regularity and junction conditions;
5. curvature and torsion invariants near the throat;
6. causal geodesic or field propagation analysis;
7. energy-condition analysis for the chosen matter/action;
8. a controlled limit in which the inter-region coupling is switched off.

The Schwarzschild bridge/Eintein–Rosen bridge is not to be used as evidence of traversability. A Schwarzschild/Kruskal comparison is a possible limiting benchmark only after the metric and field equations are fixed.

**Status:** **OPEN**. No throat, regularity, traversability, or energy-condition theorem is asserted here.

### Track C — `RGS_BRANCHING_BRIDGE`

**Question:** can a branched-cover construction provide a mathematically controlled map between the finite two-sheet sector and a connected two-region geometry?

Required data:
- base space (B);
- total space ~(B);
- branch locus (\mathcal B\subset B);
- local branching model;
- monodromy/permutation of sheets;
- map from the Q6/RGS combinatorial data to the cover;
- compatibility with coframe, connection, and any discrete Dirac operator.

**Status:** **OPEN**. Do not equate branching with the Anti-Twin involution without proving the relevant quotient/covering statement.

## 5. Anti-Twin: decision not yet made

The Anti-Twin sector admits at least two distinct interpretations:

- **Internal-state interpretation:** Anti-Twin labels the second component of a finite internal space. This is closest to the NCG two-point model.
- **Geometric-region interpretation:** Anti-Twin labels a second region with its own coframe and connection, connected through a throat. This is the wormhole track.

The repository should not identify these interpretations by naming convention alone. A bridge requires an explicit functor/map/intertwiner and preservation statements for the structures of interest (operator, causal order, coframe/connection, or action).

## 6. Proposed register entries

| ID | Statement | Status | What would upgrade it |
|---|---|---|---|
| RGS-2S-001 | The two-point finite operator is Hermitian for the displayed conjugate off-diagonal form and has eigenvalues \(\pm|m|\). | EXACT_CERTIFICATE | Direct symbolic or exact matrix check. |
| RGS-2S-002 | (Q_6\sqcup Q_6) has two disconnected components, 128 vertices and 384 edges. | EXACT_CERTIFICATE | Exact graph construction and component/edge count. |
| RGS-2S-003 | (Q_6\square K_2) has 128 vertices, 448 edges and degree 7. | EXACT_CERTIFICATE | Exact graph construction and degree/edge count. |
| RGS-2S-004 | A Q6-based finite spectral model can reproduce the relevant two-sheet causal structure. | HYPOTHESIS | Define a Lorentzian spectral triple and prove its causal-order theorem. |
| RGS-2S-005 | Anti-Twin is a geometric second region connected by a regular throat. | HYPOTHESIS | Construct global geometry and verify matching/regularity. |
| RGS-2S-006 | A branched cover links the NCG two-sheet model to the wormhole model. | OPEN | Construct cover and prove compatibility/intertwining. |
| RGS-2S-007 | The wormhole model has a traversable regime and acceptable energy conditions. | OPEN | Solve field equations and analyse causal curves and stress-energy. |

## 7. Minimal verification programme

1. Build both (G_{\sqcup}) and (G_{\square}) explicitly and test vertex/edge/component/degree counts.
2. Construct (D_F(m)), test Hermiticity, eigenvalues, and (m=0) decoupling.
3. Choose and document the Q6 operator (D_{Q_6}); compare adjacency and incidence/Hodge–Dirac options rather than silently interchanging them.
4. Test symmetry covariance under the already established Q6/RGS actions.
5. Only then formulate a Lorentzian spectral-triple candidate and identify every axiom still unverified.
6. Treat the throat model as a separate first-order geometric variational problem with independent (e) and ω.
7. Attempt a bridge between tracks A and B only after both are independently well-defined.

## 8. References

1. N. Franco and M. Eckstein, “Causality in noncommutative two-sheeted space-times,” *Journal of Geometry and Physics* 96 (2015), 42–58. DOI: [10.1016/j.geomphys.2015.05.008](https://doi.org/10.1016/j.geomphys.2015.05.008); arXiv: [1502.04683](https://arxiv.org/abs/1502.04683).
2. M. Eckstein, “Hidden Causal Structure of Gauge Theories,” lecture slides (2016), for an expository presentation of the finite two-point algebra/operator and causal threshold. Treat as lecture material, not as the primary theorem source: [PDF](https://www.noncommutativegeometry.nl/wp-content/uploads/2016/04/Eckstein.pdf).

## 9. Epistemic warning

This dossier is a research specification, not a claim that RGS, PSU, Anti-Twin, Q6, or Haramein's PSU proposal has been experimentally validated or shown equivalent to established NCG or wormhole models. Literature results are cited only for the mathematical models actually studied by their authors. All RGS identifications and physical interpretations remain explicitly provisional until the listed constructions and tests are completed.


## 10. Exact finite checks added

The repository now includes `audits/rgs_q6_two_sheeted_exact_checks.py`, a standard-library-only executable audit. It checks:

- Q6: 64 vertices, 192 undirected edges, degree 6, one connected component;
- disjoint double: 128 vertices, 384 within-sheet edges, two components;
- Cartesian double: 128 vertices, 448 edges, one component, degree 7;
- exactly 64 matched cross-sheet edges in the Cartesian product;
- Hermiticity of the finite two-point operator for representative real and complex couplings;
- eigenvalues \(\pm|m|\) and the zero-coupling limit.

Run locally with:

```bash
python audits/rgs_q6_two_sheeted_exact_checks.py
```

A GitHub Actions workflow, `.github/workflows/rgs-two-sheet-exact-checks.yml`, runs this audit on relevant pushes and pull requests.

**Validation boundary:** the finite combinatorial and 2×2 operator checks are exact finite checks. They do not test a Lorentzian spectral triple, a continuum limit, a branched-cover bridge, a wormhole throat, traversability, energy conditions, or any physical prediction.
