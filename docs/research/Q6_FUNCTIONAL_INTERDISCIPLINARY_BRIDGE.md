# Q6 as a Cross-Disciplinary Mathematical Interface
## Functional analysis, operator transport, noncommutative structures, states, and moduli

**Date:** 2026-12-18  
**Status:** Research framework / programme definition. This document records a proposed architecture; it does not claim that all bridges below have already been constructed or proved.

## 1. Purpose

The aim is to investigate whether the six-dimensional binary cube
\[
Q_6=(\mathbb Z_2)^6,\qquad |V(Q_6)|=64,
\]
can serve as a common *combinatorial interface* through which mathematically distinct theories can be related without identifying their underlying objects or laws.

The intended scope is broader than a graph-to-continuum limit. It includes:

- functional-analytic settings: Hilbert, Banach, Sobolev, Fréchet, and projective-limit spaces;
- operator and geometric structures: discrete connections, transport, holonomy, curvature, and bundles;
- algebraic and noncommutative structures: observable algebras, representations, cocycles, and phases;
- states and representations: positive states, GNS, KMS, and Fock constructions;
- indefinite inner-product settings: Krein spaces, kept distinct from ordinary Hilbert-space positivity;
- parameter spaces and moduli: families of geometries and associated Hilbert or Fock bundles, with Teichmüller theory as a possible specialised setting.

The guiding principle is **structural translation, not universal reduction**: Q6 may provide a common finite combinatorial skeleton, while each discipline retains its own mathematical definitions, assumptions, and invariants.

## 2. The Q6 combinatorial layer

Let
\[
V=\{0,1\}^6,\qquad
(x,y)\in E \iff d_H(x,y)=1.
\]
The cube has 64 vertices and 192 undirected edges. Its higher-dimensional cubical cells provide a natural cochain complex
\[
C^0(Q_6)\xrightarrow{D_0}C^1(Q_6)
\xrightarrow{D_1}C^2(Q_6)\xrightarrow{D_2}\cdots,
\qquad D_{k+1}D_k=0.
\]
The relation \(D^2=0\) is the algebraic foundation for discrete differential calculus and Hodge theory.

The distinguished partition
\[
64=1+7_L+7_R+49
\]
may be used when a model supplies a justified interpretation of those sectors. It must not be imposed as a physical or disciplinary classification without an explicit map and evidence.

Q6 is the reference finite structure. It is not, by itself, a continuum approximation sequence, a manifold, a moduli space, or a quantum state space.

## 3. Functional-analytic interfaces

### 3.1 Hilbert spaces

For a positive vertex weight \(\mu\), define
\[
H_0=\ell^2(V,\mu),\qquad
\langle u,v\rangle_{H_0}
=\sum_{x\in V}\mu(x)\overline{u(x)}v(x).
\]
Analogous weighted inner-product spaces can be defined on edges and higher-dimensional cells. Since Q6 is finite, these spaces are finite-dimensional Hilbert spaces when the weights are strictly positive.

This supplies adjoints, orthogonal decompositions, self-adjoint matrices, and spectral analysis. The choices of weights and inner products are part of the model and must be stated.

### 3.2 Banach spaces

Every normed finite-dimensional vector space is complete. Thus finite-dimensional Q6 cochain spaces are Banach spaces under any norm. The more substantive Banach-space bridge concerns infinite-dimensional completions, function spaces, and operator domains associated with a continuum or limiting model.

### 3.3 Discrete Sobolev and energy spaces

For symmetric nonnegative edge weights \(w_{xy}\), define a graph energy
\[
\mathcal E(u,v)=\frac12\sum_{\{x,y\}\in E}
w_{xy}\,\overline{(u(x)-u(y))}(v(x)-v(y)).
\]
A discrete first-order energy norm can be written
\[
\|u\|_{H^1(Q_6)}^2=\|u\|_{H_0}^2+\mathcal E(u,u).
\]
This is a finite-dimensional discrete analogue of a Sobolev norm. It measures variation across adjacent vertices. Higher-order, vector-valued, and cochain versions require their own definitions.

For a continuum space \(M\), the standard model is
\[
H^1(M)=\{u\in L^2(M):\nabla u\in L^2(M)\},
\]
with suitable interpretation of weak derivatives and boundary conditions. A rigorous bridge requires specified discretisation and identification maps, not just a visual resemblance between Q6 and \(M\).

### 3.4 Fréchet spaces and smooth structures

A typical smooth-function space is \(C^\infty(M)\), equipped with a countable family of seminorms, for example on a compact Riemannian manifold:
\[
p_k(f)=\sum_{j=0}^{k}\|\nabla^j f\|_\infty.
\]
A single finite Q6 model cannot itself encode arbitrary smooth regularity or an infinite family of seminorms. A possible bridge requires a compatible family of refinements or approximating spaces, together with a projective-limit or other explicitly defined construction. The topology and compatibility maps must be specified.

### 3.5 Projective families of Hilbert spaces

A projective system may consist of Hilbert spaces \(H_n\) and compatible continuous maps
\[
T_{n+1,n}:H_{n+1}\to H_n.
\]
Its projective limit can encode compatible data across resolutions. Under suitable additional conditions it may carry a Fréchet topology. This is a candidate mechanism for connecting finite Q6-level models to richer spaces; it is a construction to develop, not an automatic consequence of Q6.

## 4. Discrete transport, connections, and holonomy

Assign a fibre \(\mathcal H_x\) to each vertex. To each oriented edge \(e:x\to y\), assign a transport map
\[
U_e:\mathcal H_x\to\mathcal H_y.
\]
If the fibres are Hilbert spaces, one may impose unitarity, \(U_e^*U_e=I\), and compatibility with reversal, \(U_{\bar e}=U_e^{-1}\).

For a path \(\gamma=e_n\cdots e_1\), define path transport by composition:
\[
U_\gamma=U_{e_n}\cdots U_{e_1}.
\]
For a closed path based at \(x\), this gives an automorphism of \(\mathcal H_x\), the discrete holonomy. Nontrivial loop transport and noncommuting edge transports can encode genuinely non-Abelian structure:
\[
U_{e_1}U_{e_2}\ne U_{e_2}U_{e_1},
\]
when the compositions are defined on the same fibre.

Curvature may be measured through transport around elementary faces, with precise conventions depending on the chosen discrete connection. This provides a natural interface with bundles, gauge structures, phases, cocycles, and non-Abelian connections. It does not by itself establish equivalence with a continuum connection; such a claim requires a continuum model and a convergence or reconstruction theorem.

## 5. Cochains and discrete Hodge theory

Choose inner products on the cochain spaces. The adjoints \(D_k^*\) define the degree-\(k\) Hodge Laplacian
\[
\Delta_k=D_k^*D_k+D_{k-1}D_{k-1}^*.
\]
The cochain identity \(D_{k+1}D_k=0\) yields the usual algebraic framework for exact, coexact, and harmonic cochains. The precise Hodge decomposition depends on the finite-dimensional inner products and complex.

This creates a bridge to discrete differential forms, incidence operators, graph Laplacians, and (with additional hypotheses and constructions) continuum de Rham and Hodge theory. Degree-zero graph Dirichlet forms and higher-degree Hodge Laplacians should not be conflated: positivity, Markov properties, domains, and convergence statements differ by degree and construction.

## 6. Observable algebras, states, and representations

A further proposed layer is an algebra \(\mathcal A\) of observables associated with a Q6-based model. The algebra may be commutative or noncommutative; its definition must be explicit (for example, as operators on a chosen Hilbert space, or as a specified abstract *-algebra or C*-algebra).

Given a C*-algebra \(\mathcal A\) and a positive normalized state \(\omega\), the GNS construction yields
\[
(\mathcal A,\omega)\longmapsto
(\mathcal H_\omega,\pi_\omega,\Omega_\omega).
\]
This is a rigorous bridge from algebra and state to Hilbert-space representation. A Q6 application must first define the algebra, involution, norm/completion where relevant, and state.

A KMS condition is a property of a state relative to a specified one-parameter time evolution on an appropriate algebra. It is not an independent replacement for positivity or a generic label for a state.

Fock space requires additional input, typically a one-particle Hilbert space and a choice of bosonic CCR or fermionic CAR construction (with the relevant representation and, where applicable, a vacuum or quasi-free state). Thus the schematic chain
\[
Q_6\to\mathcal A\to\omega\to\mathrm{GNS}
\to\mathcal H_\omega
\]
is meaningful only after the intermediate objects and hypotheses have been supplied; a Fock construction is a further, conditional extension.

Krein spaces carry an indefinite inner product and must be treated separately from positive-definite Hilbert spaces. They may arise in specialised formulations, but ordinary GNS positivity does not automatically produce a Krein structure.

## 7. Families, bundles, and moduli

Let \(T\) be a parameter space of admissible structures. A family of Hilbert spaces may be organised as a bundle
\[
\pi:\mathcal E\to T,
\]
with fibres \(\mathcal E_t\). Connections on this bundle describe how states or representations vary with parameters. Under suitable hypotheses one may similarly study bundles of Fock spaces or projective Hilbert spaces.

Teichmüller space is a possible specialised parameter space when the problem genuinely concerns marked complex or conformal structures on a surface. It is not a generic moduli space for every Q6 model. Any proposed relationship must specify the geometric objects being parametrised, the equivalence relation, and the bundle or representation carried over the moduli space.

## 8. Discrete-to-continuum bridge: a separate, conditional programme

For a family of discretisations \(X_h\), one may define Hilbert spaces \(H_h\), quadratic forms \(\mathcal E_h\), and identification maps to a candidate limit space \(H\). Mosco convergence is one possible framework for proving convergence of closed forms. In a suitable setting it yields strong resolvent convergence of the associated self-adjoint operators.

Spectral convergence requires further compactness or collective compactness assumptions; it does not follow from a formal resemblance or from Mosco convergence alone in every setting. A single 64-vertex Q6 graph is not a parameter \(h\to0\) family. A refinement scheme, a target space, identification maps, and uniform estimates must be constructed.

## 9. Proposed common architecture

The research architecture can be summarised as
\[
\boxed{
\text{Q6 combinatorics}
\to
\text{cochains and fibres}
\to
\text{transport and operators}
\to
\text{algebras and states}
\to
\text{representations}
\to
\text{families and continuum theories}.
}
\]
This is a network of interfaces, not necessarily a single linear pipeline. Different applications may enter at different layers and preserve different invariants.

A useful abstract record for an application is
\[
\mathfrak S=(X,\mathcal A,\omega,\mathcal H,\mathcal G),
\]
where:
- \(X\) is the configuration or combinatorial base;
- \(\mathcal A\) is a specified observable algebra;
- \(\omega\) is a state or positive functional when applicable;
- \(\mathcal H\) is a representation space;
- \(\mathcal G\) is a specified symmetry, transport, or transformation structure.

This tuple is an organisational template, not a theorem and not a universal definition applicable without modification to every discipline.

## 10. Verification programme and epistemic status

The following tasks should be treated as separate proof obligations:

1. **Finite Q6 Hilbert layer — exact construction.** Define weights, inner products, adjoints, and operator domains on vertex and cell cochains.
2. **Discrete Sobolev layer — exact construction after choices.** Define graph energies and verify positivity, kernel, and norm properties for the selected weights and boundary conditions.
3. **Transport layer — exact construction after choices.** Define fibres, edge maps, inverse-edge compatibility, path composition, and face holonomy.
4. **Algebra/state layer — conditional construction.** Specify the *-algebra or C*-algebra and prove positivity and normalization of the state before invoking GNS.
5. **KMS and Fock layers — conditional.** Specify dynamics for KMS; specify one-particle space and CCR/CAR data for Fock.
6. **Krein layer — separate formalism.** State the indefinite form and its compatibility conditions; do not identify it with Hilbert positivity.
7. **Fréchet/projective-limit layer — open construction.** Define the refinement system, bonding maps, seminorms, and completeness/topology.
8. **Moduli and bundle layer — application-dependent.** Define the parameter space, fibres, local triviality, and connection.
9. **Continuum and spectral limits — open theorem programme.** Construct \(X_h\), identification maps, prove form convergence and compactness estimates, then establish the desired operator or spectral conclusion.

Use epistemic labels consistently:
- **EXACT_CONSTRUCTION:** definitions and finite-dimensional identities proved from the stated data;
- **CONDITIONAL:** conclusion valid only under explicitly listed assumptions;
- **OPEN:** required construction or proof has not yet been supplied;
- **NUMERIC:** supported by computation but not by a mathematical proof.

No claim of a universal Q6 theorem, automatic continuum limit, or equivalence among Hilbert, Sobolev, Fréchet, GNS, Fock, Krein, and moduli structures is made here.

## 11. Research objective

The objective is to develop Q6 as a reusable mathematical interface for cross-disciplinary work. The success criterion is not that every theory can be reduced to Q6, but that selected translations can be defined precisely, their hypotheses made explicit, and the invariants they preserve proved.

The next practical step is to choose one bridge at a time—starting with the finite cochain/Hilbert/transport layer—and formalise it, then extend only where the required structures and proofs exist.


## 12. Comparison with established literature

This section separates established mathematical machinery from the possible Q6-specific contribution. The references below are a focused comparison, not an exhaustive systematic review; absence of an identical construction in this list is not proof of priority.

### 12.1 Closest methodological precedents: DEC and FEEC

Discrete Exterior Calculus (DEC) and Finite Element Exterior Calculus (FEEC) are the closest precedents for the proposed structural-translation programme.

- DEC develops discrete differential forms and discrete analogues of exterior calculus on meshes and cell complexes. It already provides a language for discrete differential operators and geometric structures.
- FEEC goes further in the direction of rigorous compatibility with continuum analysis: discrete differential-form spaces are assembled into subcomplexes, and bounded cochain projections commuting with the differential are central to stability and convergence. Its applications include Hodge Laplacians, Maxwell equations, elasticity, and eigenvalue problems.

Consequently, neither “put differential forms on a finite complex” nor “connect discrete topology to Hilbert-space PDE analysis” is a novelty claim available to this project. A Q6-specific contribution would have to identify a new, useful choice of Q6 complexes, coefficient/fibre data, symmetry actions, or inter-domain translation maps, and prove what those maps preserve.

A useful target condition, when a continuum complex is actually defined, is a commuting relation
\[
d_{\rm cont}\,I_h=I_h\,d_{\rm disc},
\]
where the domain and codomain of each map are stated. This equation is a design criterion, not something supplied automatically by the Q6 graph.

### 12.2 Graph analysis and discrete Sobolev structures

Graph Dirichlet forms, graph Laplacians, energy spaces, spectral estimates, heat flow, and intrinsic metrics are established subjects. In particular, Keller–Lenz–Wojciechowski provide a comprehensive treatment of the interaction between graph geometry, Laplacian spectral theory, Dirichlet forms, and heat flow.

The finite-dimensional energy norm in §3.3 is therefore a legitimate discrete Sobolev-type construction, but not a new Sobolev theory. The Q6-specific work lies in selecting weights, cochain degrees, boundary conditions, and symmetry constraints, then proving the relevant inequalities or spectral statements for those choices. Any continuum Sobolev claim additionally needs a refinement family and a convergence theorem.

### 12.3 Discrete connections and gauge structures

Dimakis–Müller-Hoissen explicitly develop differential calculus on discrete sets and connect graphs, topology, and gauge theory. This is a direct precedent for treating discrete spaces as carriers of differential and gauge-theoretic data. Thus edge transports, loop holonomy, and face-based curvature are established types of construction.

The possible Q6-specific question is narrower: what additional structure is obtained by placing such data on the 6-cube, and how does it interact with the automorphism group, the cubical cochain complex, and any justified sector decomposition? A claim of novelty would require an explicit construction and comparison against existing graph-connection and lattice-gauge formulations.

### 12.4 GNS, KMS, Fock, and Krein structures

The GNS theorem is standard: a positive state on a C*-algebra determines a cyclic Hilbert-space representation, unique up to unitary equivalence in the usual formulation. KMS is also established, but it is a condition relative to a specified one-parameter automorphism group (the dynamics) on an algebra. Fock space requires additional one-particle and CCR/CAR data. These are not consequences of the finite cube alone.

Krein spaces must remain a distinct branch because their inner product is indefinite. There are specialised indefinite-metric representation theories, including Krein-space versions of GNS-type constructions; therefore the correct distinction is not “GNS can never involve Krein spaces,” but rather “the ordinary positive-state C*-algebra GNS theorem yields a Hilbert representation and does not, by itself, produce an indefinite metric.”

The potential contribution is an explicit Q6-based observable algebra, a proved positive state, a specified dynamics where KMS is intended, and a carefully defined representation/fibre construction. Merely listing these theories in one diagram is an organisational proposal, not a mathematical bridge.

### 12.5 Fréchet spaces, projective limits, and continuum limits

Projective-limit constructions are a standard route to locally convex and Fréchet spaces under suitable hypotheses. A finite Q6 cochain space does not become Fréchet in a substantive smooth-function sense merely by being finite-dimensional. The projective system, bonding maps, seminorms, and resulting topology must be supplied.

Mosco convergence of Dirichlet forms is an established framework for certain varying-space or varying-measure problems. It can be relevant to a Q6 refinement programme, but only after the approximating spaces, identifications, forms, and limiting Hilbert space have been defined. A single fixed Q6 is not a sequence of finer discretisations and does not establish a continuum or spectral limit.

### 12.6 Moduli and Teichmüller theory

Hilbert bundles, representation bundles, and parameter-dependent families are established geometric constructions. Teichmüller theory is a specialised moduli theory for marked complex/conformal structures on surfaces. It should enter only if the Q6 application genuinely carries such structures; it is not a generic name for a parameter space of arbitrary Q6 models.

### 12.7 Literature-to-project assessment

| Proposed Q6 interface | Status in the literature | What remains Q6-specific |
|---|---|---|
| Finite cochains and incidence operators | Standard algebraic topology / cellular cohomology | Exact complex chosen and verified |
| Discrete forms and Hodge operators | DEC and FEEC are mature frameworks | Q6 weights, symmetries, and target application |
| Hilbert and graph-energy/Sobolev structures | Standard finite-dimensional analysis and graph Dirichlet theory | Sharp Q6 inequalities or application-specific estimates |
| Edge connections, holonomy, curvature | Existing graph and lattice gauge formalisms | Q6-specific representation and symmetry constraints |
| GNS and KMS | Established operator-algebraic theory | Explicit Q6 observable algebra, state, and dynamics |
| Fock and Krein structures | Established, but mathematically distinct constructions | Explicit input data and compatibility with Q6 |
| Fréchet/projective limits | Established functional analysis | A concrete compatible Q6 refinement system |
| Continuum/spectral convergence | Established frameworks such as FEEC and Mosco convergence | A proved Q6 approximation theorem |
| Moduli and bundles | Established differential/geometric theory | A defined Q6 family over a meaningful parameter space |
| One integrated Q6 interoperability architecture | No claim of priority is made | Potential contribution if the maps and preserved invariants are constructed and proved |

## 13. Cubical-complex convention: graph, 2-skeleton, and full cube

The phrase “Q6 cochain complex” must always identify which cell complex is intended. Three objects are distinct:

1. **The graph Q6:** 64 vertices and 192 undirected edges. Its graph cycle rank is
   \[
   192-64+1=129.
   \]
   The graph alone defines the vertex-to-edge incidence map, but it does not contain square 2-cells.

2. **The cubical 2-skeleton \(Q_6^{(2)}\):** it has 64 vertices, 192 edges, and 240 square faces. Its Euler characteristic is
   \[
   \chi(Q_6^{(2)})=64-192+240=112.
   \]
   With the previously audited ranks \(\operatorname{rank}D_0=63\) and \(\operatorname{rank}D_1=129\), its Betti numbers are
   \[
   (b_0,b_1,b_2)=(1,0,111).
   \]
   The nonzero \(b_2\) is a feature of the truncated 2-skeleton: its square-face cycles have not yet been quotiented by the boundaries of 3-cells.

3. **The full cubical 6-cube:** it contains cells in every dimension, with cell counts
   \[
   (f_0,f_1,f_2,f_3,f_4,f_5,f_6)
   =(64,192,240,160,60,12,1).
   \]
   It is contractible, so its homology is \(b_0=1\) and \(b_k=0\) for \(k>0\). In particular, the 160 three-cells supply the next boundary relations that kill the 111-dimensional second homology of the 2-skeleton.

Therefore, the statements “cycle rank 129,” “the 2-skeleton has Betti numbers (1,0,111),” and “the full cube is contractible” are compatible, but refer to different algebraic objects. They must not be merged into one Hodge calculation. Every matrix dimension, rank, Laplacian, and Betti claim in future work should name the chosen complex and its truncation explicitly.

## 14. Bibliography and entry points

1. D. N. Arnold, R. S. Falk, R. Winther, “Finite element exterior calculus, homological techniques, and applications,” *Acta Numerica* 15 (2006), 1–155. DOI: [10.1017/S0962492906210018](https://doi.org/10.1017/S0962492906210018). Foundational FEEC survey, including subcomplexes and commuting projections.
2. D. N. Arnold, R. S. Falk, R. Winther, “Finite element exterior calculus: from Hodge theory to numerical stability,” *Bull. Amer. Math. Soc.* 47 (2010), 281–354. [arXiv:0906.4325](https://arxiv.org/abs/0906.4325). Hilbert-complex framework and stability/convergence conditions.
3. M. Desbrun, A. N. Hirani, M. Leok, J. E. Marsden, “Discrete Exterior Calculus,” [arXiv:math/0508341](https://arxiv.org/abs/math/0508341). Discrete differential forms and operators.
4. A. Dimakis, F. Müller-Hoissen, “Discrete differential calculus: graphs, topologies and gauge theory,” [arXiv:hep-th/9404112](https://arxiv.org/abs/hep-th/9404112); DOI: [10.1063/1.530638](https://doi.org/10.1063/1.530638). Discrete differential calculus and gauge structures on graphs.
5. M. Keller, D. Lenz, R. K. Wojciechowski, *Graphs and Discrete Dirichlet Spaces*, Springer, 2021. DOI: [10.1007/978-3-030-81459-5](https://doi.org/10.1007/978-3-030-81459-5). Graph Dirichlet forms, spectral geometry, heat flow, and intrinsic metrics.
6. A. V. Kolesnikov, “Mosco convergence of Dirichlet forms in infinite dimensions with changing reference measures,” *Journal of Functional Analysis* 230 (2006), 382–418. DOI: [10.1016/j.jfa.2005.06.002](https://doi.org/10.1016/j.jfa.2005.06.002). One reference for Mosco convergence in a varying-measure setting.
7. For the GNS construction, use a standard C*-algebra/operator-algebra text and state the hypotheses explicitly: a C*-algebra and a positive state (or the corresponding positive functional formulation). For KMS, cite a source for the chosen convention and the specified C*-dynamical system; do not cite “KMS” without defining the dynamics.
8. For Fréchet/projective-limit claims, cite the precise locally convex-space theorem used in the eventual construction. The general phrase “projective limit of Hilbert spaces” is not by itself a sufficient reference or hypothesis list.

## 15. Revised novelty statement

The literature already contains the principal mathematical tools invoked here: discrete differential calculus, graph Dirichlet forms, Hilbert complexes, compatible finite-element discretisations, graph connections, C*-algebraic states and representations, and convergence theories. The project should not present those tools as newly invented.

The defensible research question is whether a specifically defined Q6-based architecture can coordinate selected instances of these tools across different domains while preserving explicitly identified structures—for example, cochain identities, symmetry actions, positivity, holonomy classes, or spectral data. This remains a **research programme / OPEN** until the relevant maps, assumptions, and preservation theorems are provided. No priority claim is made by this focused bibliography.


## 16. First worked bridge: finite Q6 Hilbert energy and edge transport

This section fixes one concrete finite model as the first target for formalisation. It deliberately stops before Fréchet limits, GNS, or continuum reconstruction.

### 16.1 Vertex Hilbert space

Let \(V=\{0,1\}^6\) and choose a strictly positive weight \(\mu:V\to(0,\infty)\). Define
\[
H^0_{Q_6}=\{f:V\to\mathbb C\},\qquad
\langle f,g\rangle_0
=\sum_{v\in V}\mu(v)\overline{f(v)}g(v).
\]
Because \(V\) is finite and every weight is positive, this is a finite-dimensional Hilbert space. In particular, completeness is automatic; no infinite-dimensional completion is involved. The unweighted model is the special case \(\mu(v)=1\).

The positivity statement is exact:
\[
\langle f,f\rangle_0
=\sum_{v\in V}\mu(v)|f(v)|^2\geq0,
\qquad
\langle f,f\rangle_0=0\iff f=0.
\]
The induced norm is \(\|f\|_0=\sqrt{\langle f,f\rangle_0}\).

### 16.2 Edge cochains and discrete differential

Use directed coordinate incidences \(\widetilde E=V\times\{0,\ldots,5\}\), with target \(v^i\) obtained by flipping coordinate \(i\). Define
\[
(d_0f)(v,i)=f(v^i)-f(v).
\]
This is a linear map from vertex functions to directed edge cochains. Reversal is represented by the involution \((v,i)\mapsto(v^i,i)\), and
\[
(d_0f)(v^i,i)=-(d_0f)(v,i).
\]
The directed set has 384 incidences, i.e. each of the 192 undirected edges occurs twice. Therefore an undirected-edge energy can be represented by a factor \(1/2\):
\[
\mathcal E(f,g)
=\frac12\sum_{v\in V}\sum_{i=0}^{5}
w(v,i)\,
\overline{(d_0f)(v,i)}(d_0g)(v,i),
\]
provided the edge weights obey the reversal symmetry \(w(v,i)=w(v^i,i)>0\). Then \(\mathcal E(f,f)\geq0\), and its kernel consists exactly of functions constant on each connected component. Since Q6 is connected, the kernel is the constant functions.

This energy is a finite graph Dirichlet form. Calling its associated norm a discrete \(H^1\)-norm is appropriate after adding the vertex norm:
\[
\|f\|_{H^1(Q_6)}^2=\|f\|_0^2+\mathcal E(f,f).
\]
It is not the Sobolev space \(H^1(M)\) of a continuum manifold.

### 16.3 Fibrewise Hilbert transport

For the first transport model, fix a finite-dimensional Hilbert space \(K\) and place a copy \(K_v\cong K\) at each vertex. For each directed incidence \((v,i)\), choose a unitary map
\[
U(v,i):K_v\to K_{v^i},
\qquad U(v^i,i)=U(v,i)^{-1}=U(v,i)^*.
\]
For a path \(\gamma=e_n\cdots e_1\), set
\[
U_\gamma=U(e_n)\cdots U(e_1).
\]
The transport around a square is the composition along its four oriented sides. Its conjugacy class is invariant under vertexwise changes of fibre frame (gauge transformations). Flatness means that every elementary square holonomy is the identity. Nontrivial holonomy around larger loops may remain even when local square curvature vanishes, depending on the complex and topology being considered.

The finite model is therefore a graph-indexed family of Hilbert fibres with unitary edge maps. It is not yet a Hilbert bundle over a continuum base.

### 16.4 Exact proof targets for the Lean development

The first formalisation should be split into small declarations and checked independently:

1. q6_vertex_card: exactly 64 vertices.
2. flip_involutive and flip_commute: coordinate flips are involutions and distinct flips commute.
3. vertexInner: weighted complex inner product on functions on vertices.
4. vertexInner_conj_symm, vertexInner_add_left/right, vertexInner_smul_left/right, and vertexInner_posDef: inner-product axioms with the convention linear in the second argument.
5. edgeDifferential: the map d0, its linearity, and antisymmetry under edge reversal.
6. edgeEnergy: weighted energy, nonnegativity, and characterisation of its kernel by constancy along edges; use Q6 connectivity to obtain global constancy.
7. unitaryEdgeTransport: edgewise unitary maps and inverse-edge compatibility.
8. squareHolonomy: the four-step composition and its covariance under vertexwise gauge transformations.

A packaged InnerProductSpace instance should be added only after the underlying inner-product axioms compile against the repository's actual Mathlib version. The current repository snapshot contains Lean source files but no visible lakefile or lean-toolchain at the root; therefore this document does not label any new Lean declaration as compiled or verified. The immediate engineering prerequisite is to identify and pin the actual Lean/Mathlib build environment before committing executable formalisation.

### 16.5 Scope boundary

The result of this first stage, once formalised, will be an **EXACT_CONSTRUCTION** of a finite weighted Hilbert space, a graph differential, a Dirichlet energy, and a unitary edge-transport system on Q6. It will not prove:
- a Fréchet or projective-limit construction;
- a continuum Sobolev or de Rham limit;
- a GNS or KMS representation;
- a Fock or Krein extension;
- a Teichmüller/moduli interpretation.

Those remain separate conditional or open programmes. This boundary prevents a finite-dimensional construction from being overstated as a universal bridge.
