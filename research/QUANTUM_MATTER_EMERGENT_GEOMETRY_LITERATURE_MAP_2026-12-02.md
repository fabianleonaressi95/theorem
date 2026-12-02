# Research map: quantum phases, topological order, emergent geometry and open-system dynamics

**Date:** 2026-12-02  
**Input provenance:** user-provided Facebook Groups Scraper export from the group `https://www.facebook.com/share/g/1AFiWfFN9H/`. The supplied excerpt contains records 101–128 from a scrape reporting 294 output records. This note covers only the supplied excerpt; it does not claim to classify all 294 records or validate the posts.

## 1. Purpose and epistemic policy

This is a literature-discovery and research-positioning map for the THEOREM RGS–PSU–PRISM–Q6 programme. The group description identifies research-level interests in highly entangled many-body systems, emergence of elementary particles and spacetime, local operator subalgebras, categorical symmetry, topological order, category theory and holography.

The posts are **discovery leads**, not peer-review endorsements and not evidence for the RGS–PSU–PRISM–Q6 model. The arXiv identifiers below are transcribed from the supplied export. Before formal citation, each record needs bibliographic verification (title, authors, version, date, publication status, and the precise theorem/model being used). Posts without a supplied identifier or complete abstract remain unresolved leads.

Use the repository's normal epistemic distinctions:
- **Established in cited source:** only after the paper and its assumptions/results have been checked.
- **Relevant mathematical framework:** a possible tool or comparison, not a result of this repository.
- **Candidate bridge:** a proposed connection to Q6/RGS/PSU requiring an explicit map or derivation.
- **Open:** no derivation or validation currently supplied.

No claim is made here that the cited works derive Q6, RGS, PSU–Anti-Twin, Sakharov gravity, a wormhole, dark energy, or a unified theory.

## 2. Thematic map

### A. Emergent geometry, graph models and holography

**Lead:** arXiv:2605.28942 — *Graph-based emulation of d-dimensional curved spaces with superconducting arrays* (as described in the post). The post describes two orthogonal layers of phase-rigid wires coupled by Josephson junctions to encode graph connectivity, with Euclidean, hyperbolic and topologically nontrivial discretized geometries, including AdS-motivated examples.

**Why it matters here:** this is the closest experimental-platform lead in the excerpt for the general proposition that graph connectivity can encode geometry. It provides a useful comparison class for Q6 graph operators and discrete geometric constructions, without implying that the superconducting implementation realizes the specific Q6/RGS coframe or its continuum limit.

**Questions for a controlled comparison:**
1. What graph data are physically programmable: adjacency, edge weights, phases, higher-cell incidence, or all of these?
2. Which geometric observables are reconstructed, and with what finite-size errors?
3. Is curvature inferred from graph spectra, local plaquette data, transport, or an independently calibrated embedding?
4. Can a Q6-derived operator be mapped to the circuit's effective Hamiltonian while preserving locality and symmetry?

**Status in THEOREM:** candidate external comparison; no intertwiner, circuit Hamiltonian, or experimental validation has been established.

### B. Higher-rank gauge theories, fractons and multipole symmetry

**Lead:** arXiv:2603.12313v2. The post reports minimal Ising models on corner-sharing-octahedra lattices, a classical spin-1/2 analogue of a U(1) X-cube model, cage-net structures, lineon excitations carrying a quadrupole moment of the form (3z²-r²), and a proposed spinon-bound-state-condensation mechanism for higher-rank gauge theories.

**Related lead:** arXiv:2606.19873. The post describes random local stabilizer codes in three dimensions, generalized Haah-type constructions for qutrits, broken translation symmetry, absence of string logical operators, and numerical evidence concerning fractal logical operators and ground-state degeneracy.

**Why they matter here:** they offer concrete examples in which lattice constraints, restricted mobility, multipole moments and code structure are tied together. These are relevant comparison points for Q6 cell complexes, graph Laplacians, discrete gauge constraints and the distinction between local incidence data and emergent long-range sectors.

**Questions:**
- Can a Q6 cell complex support an explicitly defined higher-rank Gauss law?
- What is the exact chain/cochain degree of the charges and gauge parameters?
- Which mobility restrictions follow algebraically from the constraint, rather than from finite-size numerics?
- Can a quadrupolar representation be identified as a symmetry representation of a specified Q6 stabilizer subgroup?
- Are the relevant excitations stable under local perturbations and changes of boundary conditions?

**Status:** research leads only. No fracton phase, lineon, X-cube order, or qutrit code is claimed for Q6.

### C. Topological order, braiding, anomalies and categorical symmetry

**Lead:** arXiv:2607.02280 — Bockstein braiding. The post describes a lattice-detectable braiding-like process in one lower spatial dimension than ordinary linking, related to Bockstein responses, 't Hooft anomalies, condensation obstructions and symmetry fractionalization.

**Related lead:** arXiv:2606.17708 (link supplied without abstract); arXiv:2606.26235 (chiral mixed-state phases and relative-entropy diagnostics); arXiv:2605.28925, arXiv:2605.28967 and arXiv:2605.29113 (related mixed-state symmetry-breaking papers named in a post).

**Why they matter here:** they highlight that topological response is not exhausted by ordinary geometric linking or by pure-state diagnostics. Cohomology operations, anomaly inflow, superselection sectors and mixed-state information measures could be useful tools for classifying discrete gauge sectors and sheet-exchange structures.

**Questions:**
- Is there a well-defined cochain-level Bockstein operation on the chosen Q6 complex or on a specified quotient?
- What coefficient group and exact sequence define it?
- Can a proposed braiding process be written as a gauge-invariant lattice observable?
- Which anomaly is being matched, and what is the symmetry action on local operators?
- For mixed states, which diagnostics survive decoherence and which require knowledge of a parent pure state?

**Status:** conceptual and mathematical comparison only. No Bockstein invariant, anomaly, anyon theory or categorical symmetry has yet been derived for the RGS–PSU model.

### D. Fermionic topological order and stabilizer descriptions

**Lead:** arXiv:2606.25048. The post reports Majorana–Pauli stabilizer codes, a fermionic toric-code example using Z8 Pauli and Majorana operators, dualities generated by anyon condensation and gauging, and exact bosonization maps for Z_D^F symmetries.

**Why it matters here:** it is relevant to the repository's quaternionic/Clifford and spinorial programme, but a fermionic algebra requires careful treatment of grading, parity, locality and superselection sectors. A formal resemblance between Clifford generators and Majorana operators is not by itself a physical fermion construction.

**Questions:**
- What is the precise graded algebra and its *-representation?
- How are fermion parity and locality encoded on the graph/cell complex?
- Can the Q6 Dirac operator be coupled to a graded stabilizer system without violating the required anticommutation relations?
- What is the boundary theory and which gapped-boundary criterion is used?

**Status:** external framework to study; no fermionic toric code or bosonization map is claimed for Q6.

### E. Quantum error correction and logical spectroscopy

**Lead:** arXiv:2607.05386. The post reports high-rate, high-distance quantum LDPC codes with parameters including [[4770, 784, <50]] and [[5278,1456,<70]], low check weight, and a method termed “logical spectroscopy” for identifying logical operators in lifted-product codes.

**Why it matters here:** the Q6 graph and cubical Hodge structure provide finite combinatorial objects on which one can define boundary maps, cycle/cocycle spaces and candidate CSS complexes. The useful connection is methodological: logical operators can be studied through kernels, quotients and spectral/structural diagnostics. It does not follow that Q6 already defines a good quantum code.

**Questions:**
- Which chain complex gives the CSS pair, and is the required orthogonality condition exact?
- What are the encoded dimension and distance under explicit boundary conditions?
- Can logical operators be enumerated or spectrally localized?
- Are asymptotic rate and distance claims possible, or is the result finite-size only?

**Status:** candidate application of algebraic topology and coding theory; no code parameters are claimed for Q6.

### F. CFT, Lindbladian dynamics and non-equilibrium phases

**Lead:** arXiv:2607.08827. The post describes exactly solvable Lindbladian dynamics in free Majorana CFTs, selected WZW models and rational CFT subspaces with Verlinde topological-defect-line jump operators, including a topological-charge-sector dephasing interpretation.

**Related lead:** arXiv:2606.00214, described as a q-Möbius ground-state-overlap method for extracting central charge from spatially deformed Hamiltonians, tested on several critical lattice models and a Chern-insulator edge.

**Why they matter here:** these papers point toward a precise route from operator algebras and symmetry sectors to open-system evolution and conformal diagnostics. They may inform the repository's interest in supertraces and spectral observables, but Lindblad evolution is not interchangeable with a Hamiltonian flow or a Euclidean heat semigroup.

**Questions:**
- What is the exact GKSL generator, its domain, and the operator subspace on which solvability holds?
- Which conserved or topological sectors survive the jump operators?
- Can a finite Q6 operator algebra reproduce the relevant closure relations?
- Does a proposed supertrace have an index theorem behind it, or is it merely a finite spectral identity?
- What finite-size scaling is required before extracting a central charge?

**Status:** external analytical framework; no CFT limit or exactly solvable Lindbladian has been derived from Q6.

### G. Symmetry, entanglement and chirality

**Lead:** arXiv:2607.12053. The post reports sharp peaks in the entangling power of the asymmetric quantum Rabi time-evolution operator at integer bias values associated with a hidden symmetry.

**Related lead:** the many-body-chirality talk announcement in record 112, describing an obstruction to transforming a state to its complex conjugate by finite-depth local operations, including examples not detected by some conventional chiral diagnostics.

**Related lead:** a post on quantum groups protecting hydrodynamic modes at nonzero temperature (record 109; no paper identifier supplied).

**Why they matter here:** these examples reinforce the need to distinguish a symmetry visible in the Hamiltonian from a hidden or categorical symmetry, and to distinguish entanglement diagnostics from complete phase invariants. They also suggest studying antiunitary operations, complex conjugation, finite-depth circuits and symmetry-protected hydrodynamic sectors.

**Questions:**
- Which symmetry group acts on the exact Hilbert space, and how is it represented?
- Is the symmetry unitary, antiunitary, categorical, or emergent only in a restricted sector?
- What is the finite-depth equivalence relation?
- Can the relevant entanglement or chirality diagnostic be computed on a Q6-derived state family?

**Status:** possible diagnostics and comparison models; no hidden symmetry or chiral phase is claimed for the repository's constructions.

### H. Quantum cellular automata and algebraic K-theory

**Lead:** the RIKEN–IPMU QCA/K-theory workshop announcement (record 121), describing a classification programme for quantum cellular automata by an algebraic K-theory spectrum.

**Why it matters here:** QCA provide a natural language for locality-preserving discrete dynamics. Algebraic K-theory may classify transformations that are not captured by a naive graph automorphism group. This is relevant to the distinction between graph symmetries, local circuit equivalence and genuinely locality-preserving dynamics.

**Questions:**
- What is the QCA index or K-theory class for a candidate Q6 update?
- Which locality notion is used on the finite cube graph and in any proposed thermodynamic limit?
- Are two transformations related by a finite-depth circuit, stable equivalence, or only by a nontrivial QCA class?

**Status:** research direction; no QCA classification of Q6 is currently established.

### I. Cosmology and emergent spacetime

**Lead:** record 128 announces Neil Turok's “A Simpler Cosmology” talk and summarizes a proposal emphasizing known laws and CPT symmetry, with claims concerning large-scale geometry and primordial perturbations. The supplied abstract is truncated, so this record is not sufficient for a technical comparison.

**Why it matters here:** this is a prompt to compare cosmological proposals at the level of explicit assumptions, perturbation spectra, observables and falsifiability—not to import a cosmological conclusion into the RGS programme.

**Questions:**
- What action, background solution and perturbation variables are specified?
- Which observations distinguish the proposal from inflationary or standard cosmological baselines?
- What are the exact predictions and uncertainty budgets?
- Is there a mathematically defined map from a discrete Q6 model to a Lorentzian cosmological spacetime?

**Status:** incomplete literature lead; no cosmological result is adopted.

## 3. Crosswalk to current THEOREM work

| External theme | Existing repository work that may be compared | Missing bridge (must be proved or tested) |
|---|---|---|
| Graph-emulated curved spaces | Q6 graph, discrete Hodge/Dirac, RGS coframe and spin-connection work | Explicit geometry map, locality, curvature observable, convergence |
| Fracton / higher-rank gauge theory | Q6 cell complex, incidence operators, gauge-covariant links | Higher-rank Gauss law, charge sectors, mobility theorem |
| Topological order / Bockstein | Cubical cohomology, PSU–Anti-Twin sheet exchange | Coefficient system, Bockstein map, gauge-invariant response, anomaly |
| Fermionic stabilizers | Quaternionic/Clifford Q6 constructions | Graded Hilbert space, parity, CAR/Majorana relations, locality |
| Quantum LDPC | Q6 chain complex and Betti/homology audits | CSS construction, logical dimension, distance and scaling |
| CFT / Lindblad | Hodge spectra, heat traces, supertrace work | A specified continuum limit, GKSL generator, conformal data |
| Chirality / hidden symmetry | Q6 automorphisms, sheet involution and projectors | State-space action, antiunitary symmetry, finite-depth obstruction |
| QCA / K-theory | Q6 graph automorphisms and discrete dynamics | Locality-preserving automorphism and stable K-theory class |
| Cosmology | RGS Lorentzian-lift and spectral-geometry research | Lorentzian action, field equations, perturbations and observables |

### Important distinction concerning supertraces and SUSY

The exact finite cubical Hodge supertrace already present in the repository is a mathematical identity of a specified finite complex. It must not be conflated with:
1. a physical supersymmetry algebra with supercharges and a Hamiltonian;
2. a supersymmetric cancellation between bosonic and fermionic quantum fields;
3. a topological index in a continuum quantum field theory;
4. a Lindbladian or mixed-state invariant.

A future bridge must define the graded state space, supercharge(s), operator domains, algebra, symmetry action and limiting procedure. The same discipline applies to any proposed Sakharov-induced gravitational term: a finite heat trace or determinant is not by itself a renormalized effective action or a derivation of Newton's constant.

## 4. Prioritized research tasks

1. **Bibliographic verification:** resolve the arXiv metadata and version for every identifier in this note; obtain the full text before citing a result.
2. **Q6 chain-complex audit:** identify which cochain degrees and boundary conditions could support a CSS code or a higher-rank gauge constraint; compute kernels, images, homology and logical quotients exactly.
3. **Symmetry and locality audit:** separate graph automorphisms, internal gauge transformations, sheet exchange, finite-depth circuits and QCA.
4. **Topological response prototype:** define a coefficient group and a candidate Bockstein operation on an explicit finite complex; test gauge invariance and boundary dependence.
5. **Open-system prototype:** define a finite GKSL generator on a selected Q6 operator algebra and test complete positivity, trace preservation, invariant sectors and exact solvability. Do not label it CFT without a controlled scaling limit.
6. **Geometry comparison:** choose one graph-geometry observable and compare Q6 predictions with a published graph-based circuit construction under matched graph sizes and boundary conditions.
7. **Falsification ledger:** for every proposed physical bridge, state a null model, observable, finite-size scaling requirement and a result that would disconfirm the bridge.

## 5. Source inventory transcribed from the supplied excerpt

The following identifiers and records were visible in the supplied export. They are retained as discovery references, not as verified bibliographic entries:

- [arXiv:2603.12313v2](https://arxiv.org/abs/2603.12313v2) — classical spin-1/2 / higher-rank gauge and cage-net lead.
- [arXiv:2607.12053](https://arxiv.org/abs/2607.12053) — asymmetric quantum Rabi model and hidden-symmetry/entangling-power lead.
- [arXiv:2607.08827](https://arxiv.org/abs/2607.08827) — exact Lindbladian dynamics in CFTs lead.
- [arXiv:2607.05386](https://arxiv.org/abs/2607.05386) — high-rate quantum LDPC and logical spectroscopy lead.
- [arXiv:2605.28942](https://arxiv.org/abs/2605.28942) — graph-based emulation of curved spaces with superconducting arrays lead.
- [arXiv:2607.02280](https://arxiv.org/abs/2607.02280) — Bockstein braiding lead.
- [arXiv:2606.17708](https://arxiv.org/abs/2606.17708) — link supplied without abstract in the export.
- [arXiv:2606.26235](https://arxiv.org/abs/2606.26235) — chiral mixed-state phases lead.
- [arXiv:2606.25048](https://arxiv.org/abs/2606.25048) — Majorana–Pauli stabilizer codes lead.
- [arXiv:2606.19873](https://arxiv.org/abs/2606.19873) — random local 3D stabilizer codes lead.
- [arXiv:2605.28925](https://arxiv.org/abs/2605.28925), [arXiv:2605.28967](https://arxiv.org/abs/2605.28967), [arXiv:2605.29113](https://arxiv.org/abs/2605.29113) — related mixed-state symmetry posts.
- [arXiv:2606.00214](https://arxiv.org/abs/2606.00214) — q-Möbius overlap / central-charge extraction lead.
- [arXiv:2606.07380](https://arxiv.org/abs/2606.07380) — topologically enforced Lifshitz multicriticality lead.
- [arXiv:2606.08558](https://arxiv.org/abs/2606.08558), [arXiv:2606.20472](https://arxiv.org/abs/2606.20472), [arXiv:2605.10943](https://arxiv.org/abs/2605.10943) — links supplied without enough abstract text for classification.
- [arXiv:2606.???](https://arxiv.org/) — do not infer missing identifiers from linkless posts; recover them from the original scrape before citation.

Other excerpt records include colloquium/workshop announcements, a handbook mention, a quantum-groups/hydrodynamics statement without a paper link, and the truncated cosmology announcement. They should be recovered from the original export before being added to a formal bibliography.

## 6. Provenance and limitations

- Source is a user-provided scraper excerpt, not a direct export independently fetched by this repository.
- The excerpt shows record numbers 101–128, while the scraper overview reports 294 output records. The remaining records were not supplied in this conversation.
- Some posts contain only a URL, some contain a summary written by the poster, and some are event announcements. These evidence types are not interchangeable.
- Dates and event times in the posts may refer to past events or omit a year/time zone; they have not been normalized.
- This note is a research map and triage document, not a systematic review, citation-verified bibliography, proof, numerical audit or physical validation.
