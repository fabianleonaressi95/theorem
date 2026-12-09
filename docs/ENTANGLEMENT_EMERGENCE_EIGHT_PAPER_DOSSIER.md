# Entanglement & Emergence — eight-paper technical dossier

**Date:** 2026-12-02  
**Scope:** technical screening of the eight arXiv candidates listed in `ENTANGLEMENT_EMERGENCE_FIRST_SCREEN.md`. This is an abstract/available-record-level dossier, not yet a full referee-style reading of every PDF. Claims below are attributed to the papers; the THEOREM connections are research hypotheses, not theorem transfers.

## Executive assessment

The strongest and most operationally useful comparators are:

1. **Higher-Group Statistics on Lattices** — a concrete construction of defect statistics from closed operator sequences and Berry phases; useful for formulating a discrete holonomy/defect benchmark.
2. **Non-Clifford QCAs from invertible TQFTs** — makes explicit that a QCA requires an automorphism of the full local operator algebra, not merely a Hamiltonian or graph update.
3. **Twist and Shout** — gives a route from entanglement observables to defect/fusion-category data and anomalies in 2D CFT.
4. **Spinal reflected entropy** — supplies an explicit entanglement observable whose state-dependent term detects logical magic in topological stabilizer codes.

The remaining papers are equally useful as constraints: the SymTFT review supplies a taxonomy; the overlap-Weyl paper warns that reflection positivity and Hilbert-space reconstruction cannot be assumed; the fermionic CFT tensor construction is a discrete spin-structure comparator with a limited benchmark; the RP3 anomaly paper shows how torsion can enter an exact operator-algebraic degeneracy argument.

No paper in this shortlist validates RGS–PSU, Anti-Twin, the Q6-to-Lorentzian limit, or a physical interpretation of the current graph spectrum.

---

## 1. The SymTFT and Quantum Phases of Matter

**Authors:** Salvatore D. Pace, Sakura Schäfer-Nameki, Carolyn Zhang.  
**Source:** [arXiv:2611.21715](https://arxiv.org/abs/2611.21715), review submitted to *Annual Review of Condensed Matter Physics* (2026).

### Question and setting
How can ordinary and generalized symmetries of quantum many-body systems be organized in a common framework, while separating symmetry data from the microscopic details of a particular system?

### Main construction and claims
The symmetry topological field theory (SymTFT) encodes symmetry in a topological theory one dimension higher. The review explains the framework for fusion-category symmetries in (1+1)d, including its use in characterizing anomalies, classifying gapped phases, and organizing gapless phases. It surveys extensions to higher dimensions, continuous and spacetime symmetries, fermionic systems, and mixed states.

### Mathematical ingredients
- A topological theory in one higher dimension.
- Ordinary, generalized, and categorical/fusion-category symmetry data.
- Defects and anomaly data, rather than only group actions on local fields.
- A distinction between symmetry structure and the particular phase/dynamics of a model.

### What it does not establish
This is a review and framework exposition, not a proof that any arbitrary two-sheet construction defines a fusion category or a SymTFT. A ℚ2 involution alone is not fusion-category data. The relevant defect objects, fusion products, associators, duals, and anomaly indicators must be specified.

### THEOREM interface
**Candidate taxonomy only.** Use this paper to define a vocabulary and comparison matrix for T120/T122/T143. Do not relabel those records as generalized or non-invertible symmetries until the actual operators/defects and their composition laws are constructed.

**Next test:** specify a category ᴄ with objects, morphisms, tensor/fusion product, associator, duality and, if relevant, pivotal/braided structure. Then show that the proposed Q6 or two-sheet operators realize it and compute the anomaly data.

---

## 2. Twist and Shout: defect lines on the Rényi torus

**Author:** Naveen Balaji Umasankar.  
**Source:** [arXiv:2611.25032](https://arxiv.org/abs/2611.25032), 18 November 2026.

### Question and setting
Can entanglement between two intervals in a critical (1+1)-dimensional system reveal ordinary and non-invertible symmetries?

### Main construction and claims
For two intervals in a 2D CFT, the second Rényi entropy can be represented as a partition function on a torus. The paper wraps a topological defect line around one interval and defines an observable depending on the interval cross-ratio. For an on-site symmetry, this computes the overlap of a reduced density matrix with its symmetry-transformed image on one interval.

The short-distance behavior as the intervals approach one another is controlled by the lightest operator on which the defect line can end. The monodromy is constrained by the spins of such operators. The paper argues that this data can detect 't Hooft anomalies and distinguish categories that share fusion rules. It gives closed-form examples for ℤ_2, ℤ_3 and Fibonacci lines in the (E8)_1 theory, and spin-flip and Kramers–Wannier lines in the Ising model; the spin-flip result agrees with an exact critical-Ising-chain calculation.

### Mathematical ingredients
- Replica construction and second Rényi entropy.
- Torus partition function and cross-ratio dependence.
- Topological defect lines and defect-ending operators.
- Fusion-category constraints on spins/monodromy.
- Twist-field crossing equations and modular-bootstrap structure.

### What it does not establish
The setting is a 2D CFT with specified topological defects. It does not show that an arbitrary graph involution, Möbius map, or pair of sheets is a topological defect line. Nor does an entanglement observable automatically reconstruct a full fusion category in a finite Q6 model.

### THEOREM interface
**Strong candidate for an observable-design template.** It is the clearest route in this set from an entanglement quantity to symmetry/defect diagnostics. The proposed Q6 analogue must first define a Hilbert-space tensor factorization, a state or density matrix, a subsystem action, and a defect operator with well-defined endpoint sectors.

**Next test:** on a small exactly enumerable Q6 Hilbert space, define a defect insertion (D) and a reduced density matrix ρ_A. Compute a normalized overlap such as Ω_D(A)=Tr(ρ_A D_A ρ_A D_A^†) (or the precise replica observable appropriate to the model); test invariance under local deformations and compare with a no-defect baseline. This is a proposed finite-model diagnostic, not the paper's CFT formula.

---

## 3. Higher-Group Statistics on Lattices

**Authors:** Chen Yang, Yu-An Chen.  
**Source:** [arXiv:2611.16962](https://arxiv.org/abs/2611.16962), 12 November 2026.

### Question and setting
How can statistics of coupled defects of different dimensions be defined and computed directly on a lattice, including higher-group symmetry structures?

### Main construction and claims
The paper defines higher-group statistics through Berry phases of closed sequences of hopping operators and requires invariance under local modifications of those operator sequences. Its examples include:
- a closed Majorana chain (a 1D topological superconductor) embedded in 3D, with a loop-flip process of phase (+i), refining a usual ±1 loop-flip invariant through intermediate fermion-parity transfer;
- 2D ℤ_4 toric-code systems enriched by ℤ_2 charge conjugation, where charge-wall statistics distinguish models with identical anyon statistics but different gauged theories, identified as quantum doubles of (D_4) and (Q_8).

The abstract states a classification result: for a finite higher group ᵊ, statistical processes on a (d)-sphere are classified by (H_{d+2}(Bᵊ,ℤ)). The paper also describes an extension of Smith-normal-form methods and a homology-based construction intended to avoid enumerating exponentially many defect configurations.

### Mathematical ingredients
- Lattice chain/defect geometry.
- Hopping operators and closed operator sequences.
- Berry phases and invariance under local moves.
- Higher-group classifying space (Bᵊ) and integral homology.
- Smith normal form and homology classes.

### What it does not establish
The paper's higher-group data are not supplied by an arbitrary connection or graph holonomy. A Q6 cycle or face holonomy is not automatically a higher-group statistical process: one needs defect labels, allowed local moves, hopping operators, closure, and a proof of local-move invariance. The paper's dimension-specific examples also do not transfer unchanged to a six-dimensional hypercube graph.

### THEOREM interface
**Highest-value discrete-geometry comparator.** It offers a concrete target for the user's discrete transport and holonomy work, but only after the operator and defect data are defined.

**Next test:** define a finite set of defect labels and local moves on a chosen Q6 subcomplex; construct hopping operators (T_i); choose closed sequences (Gamma); compute the ordered product and Berry phase; prove invariance under a generating set of local moves. Then identify whether a classifying space and homology group actually apply. Do not infer the result from face holonomies alone.

---

## 4. Non-Clifford quantum cellular automata from invertible TQFTs

**Authors:** Meng Sun, Zongyuan Wang, Bowen Yang, Nathanan Tantivasadakarn, Yu-An Chen.  
**Source:** [arXiv:2607.21697](https://arxiv.org/abs/2607.21697), 23 July 2026.

### Question and setting
How can an invertible TQFT define a microscopic QCA, rather than merely a commuting Hamiltonian with a desired ground state?

### Main construction and claims
The paper emphasizes a crucial distinction: a topological action can produce commuting Hamiltonian generators but does not, by itself, specify an automorphism of the full local operator algebra. The authors extend the commuting generators to a complete **separator-flipper algebra** on the full tensor-product Hilbert space, thereby giving a microscopic QCA construction.

The framework unifies constructions associated with the (ℤ_8 × ℤ_2) subgroup of the Witt group in three spatial dimensions, including (U(1)_2) and (U(1)_4) QCAs. It yields generalized non-Clifford families in dimensions (d=4k-1), reformulates a 4D (w_2w_3) QCA, and constructs further families from products of Wu classes. It also constructs finite-depth circuits for 5D (w_3^2) and (w_2^3) cases, proving those examples trivial in agreement with cobordism classification.

### Mathematical ingredients
- Tensor-product Hilbert space and local operator algebra.
- Locality-preserving automorphism (the QCA itself).
- Separator-flipper algebra.
- Invertible TQFT data, Witt group and characteristic/Wu classes.
- Stable classification and finite-depth circuit triviality.

### What it does not establish
A graph update, a matrix acting on Q6 vertices, or a discrete-time evolution of a classical field is not automatically a QCA. The finite Q6 graph is not the same as the paper's spatial lattice and cell structure. The Q6 proposal needs an explicit local Hilbert space at each cell/vertex, a global algebra, and a locality-preserving automorphism with an inverse.

### THEOREM interface
**Best specification benchmark for the QCA branch.** This paper tells us exactly what must be added before using the QCA label.

**Next test:** choose a cell decomposition and local Hilbert space (mathcal H_x); define (mathcal H=igotimes_xmathcal H_x) and (mathfrak A=igotimes_xmathcal B(mathcal H_x)); define (alpha:mathfrak A	omathfrak A); prove that each local algebra maps into a bounded neighborhood and construct (alpha^{-1}). If no such automorphism is defined, retain the label “discrete dynamics”, not QCA.

---

## 5. Spinal reflected entropy reveals logical magic

**Authors:** Zong-Yue Hou, Yuzhen Zhang, Zhi-Cheng Yang, Yingfei Gu.  
**Source:** [arXiv:2611.31375](https://arxiv.org/abs/2611.31375), 23 November 2026.

### Question and setting
Can an entanglement observable reveal the magic content of a logical state stored in a topological stabilizer code?

### Main construction and claims
The paper defines **spinal reflected entropy** on a neighborhood of a spine of a surface. A disk around the spine vertex is one subsystem; bands along the noncontractible loops form the other. The reflected entropy obeys an area law with a topological correction and an additional term that depends on the encoded logical state.

For the toric code on a torus, the state-dependent term is reported to equal the stabilizer Rényi entropy (M_n(psi)) of the stored logical state plus the logarithm of the ground-state degeneracy:
[
zeta_n(psi)=M_n(psi)+log(mathrm{GSD}).
]
The abstract describes (mathrm{GSD}=4^g) for genus (g). The proposed mechanism uses the reflected double of the surface: bands close into tubes, logical Pauli operators become anyon charges threading them, and Bell sampling produces probabilities related to squared Pauli expectation values. The result is extended to higher genus and general 2D topological stabilizer codes on qubits.

### Mathematical ingredients
- Topological stabilizer codes and encoded logical Hilbert space.
- Spine decomposition of a surface.
- Reflected entropy for mixed states.
- Stabilizer Rényi entropy / logical magic.
- Logical Pauli operators and anyon-charge sectors.

### What it does not establish
This is not a generic formula for every graph or every entangled state. It relies on a 2D topological stabilizer-code structure, a surface with noncontractible cycles, and a precise subsystem partition. Q6 has a cubical graph structure, but it is not thereby a toric code or a surface code.

### THEOREM interface
**Strong candidate for a measurable Q6 experiment, conditional on building the code structure.** It provides a concrete example where geometry of a cut encodes a logical-state invariant.

**Next test:** construct a stabilizer code on a defined Q6 cell complex (if possible), identify its logical operators and code space, choose a subsystem partition, compute reflected entropy and stabilizer Rényi entropy independently, and test the predicted identity numerically. If no stabilizer code is defined, this paper remains a conceptual comparator only.

---

## 6. On reflection positivity of lattice chiral fermions

**Authors:** Zhiyao Lu, Shu-Heng Shao.  
**Source:** [arXiv:2611.20084](https://arxiv.org/abs/2611.20084), 15 November 2026.

### Question and setting
Does the overlap lattice realization of a Weyl fermion satisfy reflection positivity, as needed for standard Osterwalder–Schrader reconstruction of a physical Hilbert space?

### Main result stated by the authors
The paper reports that the overlap Weyl fermion is **not reflection positive** in two and four dimensions at finite lattice spacing. Therefore standard Osterwalder–Schrader reconstruction does not yield a Hilbert space with a self-adjoint Hamiltonian in that setup. In two dimensions the authors also report that the overlap Weyl action cannot be cut open: introducing a boundary makes the lattice action nonlocal, in line with the gravitational anomaly of the continuum theory.

The comparison is important: the overlap Dirac fermion is reflection positive, but its compact axial symmetry is not invariant under reflection; a reflection-invariant axial symmetry is noncompact. The abstract places these symmetries in an Onsager algebra.

### Mathematical ingredients
- Overlap Weyl and Dirac lattice fermions.
- Reflection positivity.
- Osterwalder–Schrader reconstruction.
- Boundary cutting/locality and gravitational anomaly.
- Axial symmetry and Onsager algebra.

### What it does not establish
It does not prove that all lattice fermions fail reflection positivity, nor that all discrete Dirac/Kähler operators share this obstruction. The conclusion is specific to the overlap Weyl construction and the stated dimensions/finite lattice spacing.

### THEOREM interface
**A mandatory caution for the Lorentzian/spinorial limit.** A discrete Dirac operator or a formal chiral decomposition is not enough to claim a physical Hilbert-space reconstruction.

**Next test:** for the actual THEOREM fermion operator, specify the reflection map Θ and test the Osterwalder–Schrader inequality
[
langle (Θ F)Fangle geq 0
]
for a generating set of positive-time observables, at finite lattice spacing. If it fails, determine whether the failure is expected, removable in a controlled limit, or signals a genuine obstruction. Keep Euclidean operator identities distinct from Lorentzian unitarity.

---

## 7. Discretising 2D Fermionic CFTs

**Authors:** Dazhuo Cheng, Hexuan Li, Gong Cheng, Ling-Yan Hung.  
**Source:** [arXiv:2611.11807](https://arxiv.org/abs/2611.11807), 9 November 2026.

### Question and setting
Can the fixed-point tensor construction for rational CFTs be extended to fermionic minimal models while retaining fermion parity and spin-structure information?

### Main construction and claims
The authors define a fermionic fixed-point tensor as a correlation function of boundary-changing operators on a triangle. They construct boundary tensors and combine them into strips to extract scaling dimensions. Modified weights for shrinkable boundary conditions and an explicit treatment of spin structures recover Neveu–Schwarz and Ramond sectors. The abstract reports convergence to exact bulk scaling dimensions for many low-energy states of the free Majorana fermion ((c=1/2)) with a minimal truncation of descendant levels.

The paper also gives a general prescription based on fermionisation of rational bosonic CFTs and modular tensor categories. It states that discretized spin structures recover the signs needed for the R/NS sectors, and proposes interpreting the collection of OPE coefficients as a state-sum of spin-TQFTs.

### Mathematical ingredients
- Rational/fermionic CFT and boundary-changing operators.
- Fixed-point tensors and coarse-graining.
- Fermion parity and spin structures.
- Neveu–Schwarz/Ramond sectors.
- Modular tensor categories and OPE coefficients.

### Evidence level and limitations
The free Majorana model is the explicit benchmark in the abstract. The broad prescription for general fermionic rational CFTs and the spin-TQFT state-sum interpretation should be treated as proposed/general-framework claims until checked case by case. Numerical convergence for the free Majorana benchmark is not a convergence theorem for arbitrary models or for Q6.

### THEOREM interface
**Useful comparator for discrete spinors and continuum spectral extraction, not a direct Q6 proof.** The relevant lesson is that spin structures and fermionic parity are explicit input data, not labels that can be added after discretization.

**Next test:** choose a small rational fermionic CFT benchmark, implement the boundary-changing tensor construction, compare NS/R spectra against exact conformal dimensions, and document truncation dependence. Only after that should one compare a Q6 Dirac/Kähler spectrum to the CFT data.

---

## 8. Center anomalies without twists: torsion, exact degeneracies, and condensates

**Author:** Mohamed M. Anber.  
**Source:** [arXiv:2611.21743](https://arxiv.org/abs/2611.21743), 16 November 2026.

### Question and setting
Can spatial torsion make a mixed center anomaly visible in an untwisted Hamiltonian Hilbert space, without imposing the usual 't Hooft twisted boundary conditions?

### Main construction and claims
The setting is (SU(2)) Yang–Mills theory at θ=π and supersymmetric Yang–Mills theory on (mathbb{R}P^3). The paper uses the torsion (H_1(mathbb{R}P^3,mathbb Z)=mathbb Z_2). The untwisted Hilbert space contains two flat sectors whose Chern–Simons invariants differ by (1/2). A center operator (U) exchanges them. The paper reports that (U) anticommutes with time reversal in Yang–Mills at θ=π and with the chiral symmetry generator in SYM; consequently every energy level is at least doubly degenerate.

The semiclassical configuration is a BPST instanton descending to a charge-(1/2) saddle on (mathbb R^4/mathbb Z_2). The paper completes the configuration in two ways: a conformal map to (mathbb R	imesmathbb{R}P^3), where it describes tunneling between center sectors, and resolution of the orbifold singularity to Eguchi–Hanson space, used to obtain the gaugino condensate at weak coupling.

### Mathematical ingredients
- Torsion homology of (mathbb{R}P^3).
- Flat (SU(2)) sectors and Chern–Simons invariants.
- Center operator and anticommutation with time reversal/chiral symmetry.
- Spectral degeneracy argument.
- BPST instanton, orbifold and Eguchi–Hanson resolution.

### What it does not establish
This is a specific gauge-theory construction on a specific spatial manifold. It does not imply that any (mathbb Z_2) sheet exchange on Q6 is an anomalous center symmetry. Torsion in (H_1(mathbb{R}P^3,mathbb Z)) is not interchangeable with a graph cycle or a (mathbb Z_2) involution. Nor does the result establish a wormhole or traversable throat in RGS–PSU.

### THEOREM interface
**A precise anomaly comparator, but presently only a distant analogy.** It suggests a useful strategy: identify a symmetry operator (U), an independent symmetry (S) (time reversal or chiral), and prove an anticommutation relation on a specified Hilbert space. Then derive degeneracy. Without those ingredients, do not claim an anomaly.

**Next test:** determine whether the proposed Q6 two-sheet operator has a well-defined action on a physical Hilbert space and whether it anticommutes with a separately defined antiunitary or chiral symmetry. Compute its spectral consequences. If no such operator algebra exists, record the RP3 paper as a comparison only.

---

## Cross-paper comparison matrix

| Paper | Core object | Main output | Closest research interface | Transfer status |
|---|---|---|---|---|
| SymTFT review | Fusion-category symmetry and higher-dimensional TFT | Anomaly/phase taxonomy | T120/T122/T143 conceptual classification | CANDIDATE |
| Twist and Shout | Defect line + two-interval Rényi observable | Cross-ratio observable, anomaly-sensitive monodromy | Entanglement/defect diagnostic | CANDIDATE |
| Higher-Group Statistics | Closed hopping-operator sequences | Berry/statistical invariants and homology classification | Discrete transport/holonomy | CANDIDATE |
| Non-Clifford QCA | Full local operator algebra | Explicit locality-preserving automorphisms | Q6 QCA definition | SPECIFICATION BENCHMARK |
| Spinal reflected entropy | Surface-code spine and reflected entropy | Logical magic from entanglement | Q6 code-space observable | CANDIDATE |
| Reflection positivity | Overlap Weyl/Dirac lattice action | Obstruction for overlap Weyl at finite spacing | Euclidean-to-Lorentzian audit | CONSTRAINT |
| Fermionic CFT discretisation | Fermionic fixed-point tensors | NS/R sectors and Majorana benchmark | Discrete spinor/continuum spectrum | CANDIDATE |
| Center anomalies on RP3 | Torsion + center operator algebra | Exact spectral degeneracy | Two-sheet/anomaly comparison | ANALOGY ONLY |

## Recommended work order for THEOREM

### Priority A — define exact mathematical objects
1. **QCA:** local Hilbert space, local algebra, locality-preserving automorphism, inverse.
2. **Defect transport:** defect labels, hopping operators, closed sequences, Berry phases, local-move equivalence.
3. **Entanglement:** state, subsystem factorization, reduced density matrix, defect insertion, entropy functional.

### Priority B — run finite falsifiable tests
4. Q6 small-subcomplex enumeration for defect-loop invariants and local-move invariance.
5. Exact diagonalization of a candidate Q6 stabilizer Hamiltonian, if one is explicitly constructed; compare code-space dimension, logical operators and entanglement observables.
6. Reflection-positivity tests for the actual discrete fermion operator, independently of any continuum narrative.

### Priority C — only after A and B
7. Fusion-category/SymTFT identification.
8. Anomaly matching or torsion-based degeneracy claims.
9. Lorentzian/spinorial continuum limit.

## Epistemic disposition

- **No THEOREM status is promoted by this dossier.**
- Existing labels (PROVED, EXACT_CERTIFICATE, NUMERICALLY_VERIFIED, CONDITIONAL, CANDIDATE, HYPOTHESIS, OPEN) remain unchanged.
- The eight external papers are not evidence that RGS–PSU is physically realized.
- The present dossier is based on the arXiv records and accessible abstracts/record-level text. Before citing detailed technical lemmas, equations or proofs from any paper, read and annotate the full PDF. In particular, the generality of the fermionic CFT prescription and all detailed hypotheses in the QCA/higher-group constructions require full-text audit.
