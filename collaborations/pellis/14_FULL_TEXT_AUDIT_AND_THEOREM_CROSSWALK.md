# Pellis — full-text audit and THEOREM crosswalk (phase II)

**Prepared:** 3 December 2026  
**Repository:** `fabianleonaressi95/theorem`  
**Parent bibliography:** [13_CORE_BIBLIOGRAPHY_AND_SOURCE_AUDIT.md](13_CORE_BIBLIOGRAPHY_AND_SOURCE_AUDIT.md)  
**Status:** source-level technical audit based on available primary full-text renderings and arXiv records. Not a referee report and not an independent replication of every numerical claim.

## 1. Executive findings

This phase moves beyond metadata and abstracts. Full-text renderings were inspected for the Pellis GSR manuscript, Pellis's 2023 *Unity Formulas* article, the SymTFT review, the Rényi defect-line paper, the non-Clifford QCA paper, and the Anber anomaly paper. For several other 2026 shortlist papers, only the abstract or partial full text was accessible in the present source environment. The per-paper status below is deliberately granular.

Four findings matter most for the collaboration:

1. **GSR's Golden Resonance Operator is not yet a predictive derivation of the fine-structure constant.** In §11, the manuscript states that any convergent φ-series in φ^{-n} can be represented as an expectation value by choosing modal weights |c_n|². It then maps the Pellis Function coefficients into those weights. The normalization factor can be absorbed into the operator or the coefficients. This establishes a representability construction, not a unique spectral prediction. The manuscript itself lists the missing steps: derive the coefficients a_k from first principles, select |Ψ⟩ dynamically/variationally, and make independent predictions (around equations 122–131; see the source sheet below).
2. **The 2023 Unity Formulas article contains a concrete geometric postulate that must be exposed as an input.** The route to its relation involving α, α_G and N_A uses the assumption that there are exactly N_A unit cells along the hydrogen/Bohr-radius scale, with a cell spacing proportional to 2e l_Pl. The resulting formula is conditional on that micro-lattice postulate and on the definitions inserted for the Planck length and gravitational coupling. It is not an independent derivation of N_A or α_G unless the cell structure and its scale are independently derived and tested.
3. **The strongest direct mathematical bridge from the 2026 shortlist to THEOREM is cochain-level locality/topology, not a generic quantum-gravity analogy.** The QCA paper constructs a locality-preserving automorphism only after completing a separator–flipper algebra on the full operator algebra. This gives a precise target test for any proposed Q6 quantum cellular automaton.
4. **No 2026 shortlist paper validates Q6→Lorentzian 4D, PSU, or the two-sheet wormhole interpretation.** They supply tools for higher-group statistics, symmetry defects, spin structures, anomalies, QCA locality, and positivity. Each transfer needs explicit chain complexes, cohomology classes, operator algebras, representations, or reflection structures.

## 2. Pellis source sheet A — Golden Spheres Resonance

**Pellis, Stergios (2025), “Fine-Structure Constant via the Golden Spheres Resonance.”** Written 11 September 2025; SSRN 5473588 posted 2 October 2025; DOI 10.2139/ssrn.5473588. A 52-page author manuscript. Full text inspected via the author-uploaded ResearchGate rendering.  
Primary records: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5473588  
Full-text mirror: https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance

### A. Mathematical construction as presented

- The hierarchy assigns φ-scaled radii to nested spheres (sections 8–9; equations 99–111). The manuscript relates the principal wave-number/frequency scale to inverse radius and describes a log-periodic spectrum.
- Spherical Helmholtz modes are invoked through spherical harmonics and Bessel roots. The boundary conditions are mentioned as determining admissible roots, but the model must still specify which boundary condition, which mode labels and which physical medium are intended for a concrete prediction.
- The Golden Resonance Operator is introduced in section 10 (equations 112–121) as a weighted operator over φ-scaled levels and harmonics.
- Section 11 (equations 122–130) represents the expectation of the operator in a chosen collective state and maps a finite Pellis φ-series to modal weights.

### B. Critical logical point: representation versus prediction

The manuscript explicitly says that any convergent φ-series in φ^{-n} can be realized as an expectation value by choosing the probabilities |c_n|² proportional to the desired weights. It then chooses the modal weights so their grouped contributions reproduce the Pellis coefficients. A normalization factor N is introduced; the text permits absorbing N into the operator or selecting coefficients such that N=1.

Consequences:

- This proves a flexible representation statement for a diagonal/weighted operator once the state weights are free.
- It does **not** show that the physical system selects those weights.
- The numerical proximity to α^{-1} is therefore not, at this stage, an eigenvalue prediction independent of the target.
- Calling the result an “eigenvalue” requires care: the displayed derivation is explicitly an expectation-value construction; an expectation value need not be an eigenvalue.

The manuscript itself acknowledges the missing physical selection mechanism. It proposes that |Ψ⟩ might be a ground collective resonance obtained by minimizing an energy functional or solving a self-consistent eigenvalue problem with inter-shell interactions. It also asks that a_k be derived as geometric counts/integrals and that the same rules predict other observables. Those are the right falsifiable milestones.

### C. Required reproduction protocol

1. Freeze the exact finite series P(φ), every coefficient a_k, the truncation K, the exponent convention, and the numerical value claimed for α^{-1}.
2. Write the operator as an explicit self-adjoint operator on a specified Hilbert space, with domain and spectrum. State whether it is diagonal in the proposed modal basis.
3. Derive the admissible modal frequencies from a fully specified boundary-value problem (geometry, PDE, boundary conditions, medium, wave speed).
4. Derive the a_k from sphere geometry or mode degeneracies without fitting α^{-1}.
5. Derive the state |Ψ⟩ from a variational principle or dynamics fixed independently of α.
6. Fix normalization once; do not move a free normalization between state, operator and target after seeing the numerical answer.
7. Compute uncertainty/sensitivity to boundary conditions, truncation, mode multiplicity, φ-exponent perturbations and coefficient perturbations.
8. Predict at least one independent dimensionless ratio or spectral fingerprint before comparing it with data.

### D. Relevance to the user's mathematics

There is a legitimate mathematical overlap with the user's symbolic series
\[
\pi_\lambda(\omega)=\sum_{n\ge0}b_n\lambda^n
\]
and Bernoulli measures, and with spectral sums of discrete Laplacians. But the GSR series is not automatically the same object: one is a symbolic coding/measure construction; the other is a proposed mode-weighted operator expectation. A bridge requires an explicit map from the symbolic sequence or measure to the mode multiplicities and a theorem preserving normalization and spectral meaning.

**Status:** FULL_TEXT_REVIEWED (source-level); NOT_REPRODUCED; predictive mechanism OPEN.

## 3. Pellis source sheet B — Unity Formulas (2023)

**Pellis, Stergios (2023), “Unity Formulas for the Coupling Constants and the Dimensionless Physical Constants.”** *Journal of High Energy Physics, Gravitation and Cosmology* 9, 245–294. DOI 10.4236/jhepgc.2023.91021. Published 31 January 2023. Full PDF inspected.  
Primary PDF: https://file.scirp.org/pdf/jhepgc_2023020115475755.pdf  
Journal record: https://doi.org/10.4236/jhepgc.2023.91021

### A. The key input in the α–α_G–N_A chain

In the discussion around equations (43)–(46), the article introduces a Planck-length relation and then invokes a proposed micro-lattice picture. The text states that spacetime is modeled as repeating unit cells and assumes exactly N_A unit cells along the hydrogen-radius/Bohr-radius scale, with a separation length tied to 2e times the Planck length. This gives a relation for N_A in terms of the Bohr scale and l_Pl; substituting the preceding l_Pl relation yields the stated “unity formula” involving α, α_G and N_A (equation 44).

The mathematical status is therefore conditional:

- The algebraic substitution can be checked once all definitions are fixed.
- The unit-cell spacing and the assertion that the number of cells is N_A are additional physical/geometric assumptions.
- The formula cannot independently derive N_A if N_A has already been inserted as the cell count.
- A numerical match obtained by using measured constants is not an independent prediction unless the micro-lattice postulate predicts a new quantity not used in constructing the relation.

### B. Dimensional and dependency audit required

The paper uses several dimensionless gravitational couplings (including particle-dependent versions) and relates them to α, mass ratios and N_A. Before accepting any “unification” formula, create a dependency graph:

- primitive measured inputs;
- definitions derived from those inputs;
- geometric postulates;
- fitted/selected exponents and numerical coefficients;
- algebraic consequences.

Then test each formula for dimensional consistency, algebraic independence and circularity. In particular, if α_G is itself defined from G and a particle mass, and l_Pl is defined from G, ħ and c, then formulas obtained by substituting those definitions must be identified as identities or reparameterizations unless a new independent constraint is introduced.

### C. Immediate audit tasks

1. Reconstruct equations 43–51 symbolically with a consistent notation table; the PDF extraction has ambiguous glyphs in some formula lines, so verify against page images before asserting exact transcription.
2. Trace the origin of the N_A cell-count postulate to its cited source and determine whether it is independently derived or assumed.
3. Recompute the numerical values with a single declared CODATA release and propagate uncertainties.
4. Identify whether the later expressions for α_G are algebraically independent or consequences of definitions already introduced.
5. Check every φ, π, e, γ approximation for number of free choices searched and whether the same constants were used to select the expression.
6. Produce out-of-sample predictions, with a preregistered selection rule and uncertainty band.

**Status:** FULL_TEXT_REVIEWED (selected derivation chain); NOT_REPRODUCED; geometric premise and independence OPEN.

## 4. Eight-paper shortlist — full-text/source-level audit

The term “full text reviewed” below means that a full-text rendering or substantial body of the paper was inspected. It does not mean every proof, appendix and numerical result was independently reconstructed.

### 4.1 Pace, Schäfer-Nameki & Zhang — SymTFT

**“The SymTFT and Quantum Phases of Matter,” arXiv:2611.21715 (16 Nov 2026), review submitted to Annual Review of Condensed Matter Physics.**  
Source: https://arxiv.org/abs/2611.21715

The review gives a systematic framework for encoding symmetry data in a topological theory one dimension higher. For fusion-category symmetries it describes topological boundaries, Lagrangian algebras, generalized charges, gapped phases and anomalies. The later sections extend the discussion to fusion higher-categories and higher-form/higher-group symmetries.

**THEOREM transfer:** useful only after identifying the symmetry category/groupoid, defects and junctions carried by the Q6 model. A two-sheet swap S with S²=1 supplies a Z₂ action at most; it does not by itself specify a fusion category, a SymTFT bulk, a Lagrangian algebra or an anomaly.

**Concrete task:** define the candidate symmetry objects and defect composition on Q6; construct the relevant cochain/classifying-space data; determine whether the action is anomalous; only then ask whether a SymTFT description exists.

**Status:** FULL_TEXT_REVIEWED (review body); no independent theorem reproduction.

### 4.2 Umasankar — defect lines on the Rényi torus

**“Twist and Shout: defect lines on the Rényi torus,” arXiv:2611.25032 (18 Nov 2026).**  
Source: https://arxiv.org/abs/2611.25032

The paper studies two intervals in a 2D CFT, where the second Rényi replica geometry is a torus. A topological defect line produces an observable depending on the cross-ratio. The small/large cross-ratio asymptotics are controlled by the lightest defect-ending operator and its spin; monodromy constrains anomaly information. Explicit examples include Z₂, Z₃ and Fibonacci lines in (E₈)₁ and Ising spin-flip/Kramers–Wannier lines. The paper compares the on-site spin-flip result with an exact critical Ising-chain computation.

**THEOREM transfer:** this is not a formula for entropy of a generic Q6 graph. It gives a stringent template: define a state, a subsystem/operator algebra, a replica construction, a defect operator and a cross-ratio-like parameter before defining the observable.

**Concrete task:** if a Q6 entanglement observable is proposed, specify the finite Hilbert space and gauge-invariant subsystem algebra, derive the replica partition function and identify the analogue of the defect Hilbert space. Do not borrow the CFT cross-ratio formula without a CFT limit.

**Status:** FULL_TEXT_REVIEWED (main body); derivations not independently reproduced.

### 4.3 Yang & Chen — Higher-Group Statistics on Lattices

**“Higher-Group Statistics on Lattices,” arXiv:2611.16962 (12 Nov 2026), 41 pages, 9 figures.**  
Source: https://arxiv.org/abs/2611.16962

The available primary record gives the abstract and bibliographic data: Berry phases are assigned to closed sequences of hopping operators, invariant under local modifications; the examples include a Majorana chain in three dimensions and charge-wall statistics distinguishing D₄ and Q₈ gauged theories. The paper reports a classification of statistical processes on a d-sphere by H_{d+2}(B𝔾, Z) for finite higher groups.

**THEOREM transfer:** the conceptual bridge is discrete topology plus operator sequences and homology. A plaquette holonomy alone is not a higher-group statistic: the required object is a closed sequence of specified hopping/defect operators, with a proof of invariance under the allowed local moves.

**Concrete task:** recover the full PDF and reconstruct the definitions, hypotheses and proof of the H_{d+2}(B𝔾,Z) classification before using it. Then determine whether Q6's cell complex and proposed defect data instantiate the same higher-group framework.

**Status:** ABSTRACT/METADATA_CHECKED; full proof not audited.

### 4.4 Sun et al. — Non-Clifford QCA from invertible TQFTs

**“Non-Clifford quantum cellular automata from invertible topological quantum field theories,” arXiv:2607.21697 (v1 23 Jul 2026; v2 5 Nov 2026).**  
Source: https://arxiv.org/abs/2607.21697

This is the most actionable discrete-operator paper in the shortlist. It emphasizes that a QCA is an automorphism of the local operator algebra for which both the map and its inverse send local operators to a uniformly bounded neighborhood. The construction extends commuting Hamiltonian generators to a complete separator–flipper algebra. The paper constructs bounded-support separator/flipper operators and verifies their commutation relations. It also distinguishes genuinely non-Clifford finite-depth circuits from nontrivial stable QCA classes; examples in five spatial dimensions are explicitly trivialized by finite-depth circuits.

**THEOREM transfer:** the user's Q6 involution/two-sheet construction is not yet a QCA unless a complete operator algebra and bounded-range automorphism are exhibited. A graph permutation, cochain map or Hamiltonian ground-state construction is insufficient.

**Concrete task:** define the local tensor-product Hilbert space (or explain the gauge-invariant algebraic replacement), propose Q6 separator and flipper generators, prove completeness and canonical commutators, and bound the support of both the automorphism and inverse independently of system size. Then classify whether it is a finite-depth circuit or a nontrivial QCA.

**Status:** FULL_TEXT_REVIEWED (main construction and selected appendices); no Q6 implementation.

### 4.5 Hou et al. — Spinal reflected entropy and logical magic

**“Spinal reflected entropy reveals logical magic,” arXiv:2611.31375 (23 Nov 2026).**  
Source: https://arxiv.org/abs/2611.31375

The abstract and opening section establish a relation in topological stabilizer codes: on a torus, a state-dependent contribution to spinal reflected entropy equals stabilizer Rényi entropy of the stored logical state plus the logarithm of ground-state degeneracy. The geometric mechanism uses a reflected-copy construction and tubes carrying logical Pauli/anyon charges.

**THEOREM transfer:** potentially relevant to the user's interest in entanglement, logical sectors and two-sheet structures, but only after a stabilizer code, ground-state/code space, logical algebra, state and spinal subsystem are defined. Q6 combinatorics alone supplies none of these.

**Concrete task:** construct a candidate chain complex/code (boundary maps and CSS checks), compute homology/logical operators, specify the state, and only then test the entropy identity.

**Status:** ABSTRACT + INTRODUCTION REVIEWED; full derivation not audited.

### 4.6 Lu & Shao — reflection positivity of lattice chiral fermions

**“On reflection positivity of lattice chiral fermions,” arXiv:2611.20084 (15 Nov 2026).**  
Source: https://arxiv.org/abs/2611.20084

The available record states that the overlap Weyl fermion is not reflection positive in two and four dimensions at finite lattice spacing; standard Osterwalder–Schrader reconstruction therefore does not produce a Hilbert space with a self-adjoint Hamiltonian. It also reports a boundary nonlocality obstruction in two dimensions, contrasted with reflection properties of overlap Dirac fermions.

**THEOREM transfer:** this is a warning, not a ready-made construction. Any Q6 fermion/two-sheet proposal that invokes a Lorentzian Hilbert-space limit must state its reflection operation and prove the relevant positivity property; chirality and locality cannot be assumed simultaneously without checking.

**Concrete task:** retrieve the full PDF, identify the exact reflection map and hypotheses, then test the chosen Q6 Dirac/fermion operator for reflection positivity at finite lattice spacing.

**Status:** ABSTRACT/METADATA_CHECKED; full proof not audited.

### 4.7 Cheng et al. — Discretising 2D Fermionic CFTs

**“Discretising 2D Fermionic CFTs,” arXiv:2611.11807 (9 Nov 2026).**  
Source: https://arxiv.org/abs/2611.11807

The record describes exact fixed-point tensor constructions for fermionic rational CFTs, with careful treatment of fermion parity and spin structure. It recovers Neveu–Schwarz and Ramond sectors and reports convergence of low-energy scaling dimensions to the free Majorana benchmark under a minimal descendant truncation. It proposes an interpretation of discretized OPE coefficients as a spin-TQFT state sum.

**THEOREM transfer:** relevant as an example of a controlled discrete-to-continuum spectral benchmark, and as a reminder that spin structure is data, not decoration. It is a 2D rational-CFT tensor construction, not a 4D Lorentzian Q6 limit.

**Concrete task:** recover the full PDF and identify the precise tensor truncation, convergence observable, spin-surface data and error control. Use as a methodological benchmark only.

**Status:** ABSTRACT + AVAILABLE RECORD REVIEWED; full derivation not audited.

### 4.8 Anber — Center anomalies without twists

**“Center anomalies without twists: torsion, exact degeneracies, and condensates,” arXiv:2611.21743 (16 Nov 2026).**  
Source: https://arxiv.org/abs/2611.21743

The paper studies SU(2) Yang–Mills at θ=π and N=1 SYM on RP³. Torsion in the spatial manifold permits a center operator to anticommute with time reversal or a chiral symmetry, enforcing at least double degeneracy of every energy level. The semiclassical configuration is related to a fractional-charge saddle on R⁴/Z₂; the orbifold can be conformally mapped to R×RP³ or resolved to Eguchi–Hanson, where the gaugino condensate is evaluated at weak coupling.

**THEOREM transfer:** relevant to torsion, global topology, anomaly operators and degeneracy. But Q6's 2-skeleton Betti numbers or a two-sheet involution do not establish the RP³ torsion class, the SU(2) center operator, its anticommutation relations or the semiclassical saddle.

**Concrete task:** compute the relevant integral (co)homology and torsion of the actual Q6 quotient/continuum candidate; construct the symmetry operators and prove their algebra on the Hilbert space; do not infer an anomaly from Betti numbers alone.

**Status:** FULL_TEXT_REVIEWED (main text and key anomaly/Eguchi–Hanson sections); independent derivation not reproduced.

## 5. Crosswalk to THEOREM: what can actually be imported?

| External result | Mathematical object needed in THEOREM | Concrete repository test | What cannot be claimed yet |
|---|---|---|---|
| Christiansen–Hu–Lin (2026) extended Regge complex | Linearized coframe/connection cochain complex | Build a cubical analogue and prove exactness/cohomology under stated hypotheses | Nonlinear Q6 Cartan equations or continuum convergence |
| Hamber–Kagel (2004) discrete Bianchi | Ordered face holonomies around a 3-cell | Exact product identity with orientations and gauge covariance | Bianchi identity from sampled curvature alone |
| FEEC (Arnold–Falk–Winther) | Subcomplexes and bounded commuting projections | Prove d_h²=0, projection commutation, stability and approximation estimates | Mosco/spectral convergence without a refinement family |
| Yang–Chen (2026) higher-group statistics | Higher-group 𝔾, hopping operators, closed processes, local moves | Enumerate processes and prove local-move invariance | “Higher-group” label from Q6 face holonomy alone |
| Sun et al. (2026) QCA | Local operator algebra and complete separator–flipper system | Prove bounded-range automorphism and inverse | QCA from a graph symmetry or Hamiltonian alone |
| SymTFT review | Fusion/higher-category symmetry and topological boundaries | Specify defects, fusion/junctions, anomaly class, boundary algebra | SymTFT from a bare Z₂ sheet swap |
| Umasankar (2026) Rényi defect observable | CFT/state/subsystem/replica/defect/cross-ratio | Derive Q6 observable from a defined state and operator algebra | Directly transplanting 2D CFT entropy formula |
| Lu–Shao (2026) reflection positivity | Reflection involution and lattice fermion action | Prove/refute positivity at finite spacing | Automatic self-adjoint Lorentzian reconstruction |
| Anber (2026) torsion anomaly | Integral torsion class and symmetry operator algebra | Compute torsion and anticommutator on candidate quotient | Inferring an anomaly from mod-2 Betti data alone |
| Pellis GSR | Self-adjoint operator, fixed mode basis, derived coefficients and state | Derive a_k and Ψ independently; predict held-out observable | α^{-1} as a first-principles eigenvalue |
| Pellis Unity Formulas | Dependency graph of primitive constants and independent geometric assumptions | Reconstruct equations and remove circular inputs | Independent derivation from algebraic rearrangement |

## 6. Priority order for the next implementation cycle

### P0 — finish the two Pellis reproductions
- GSR: transcribe the exact series and operator equations from page images; implement a parameterized notebook/script; show explicitly how arbitrary weights reproduce a chosen target; then isolate the additional dynamical assumptions needed for uniqueness.
- Unity Formulas: transcribe equations 43–51 and 132–148 from PDF page images; symbolically simplify them; list all inputs and dependencies; recompute values with a single CODATA release.

### P1 — build a Q6 topological/quantum-algebra audit
- Compute integral homology/cohomology, including torsion, for the precise Q6 cell complex and any proposed quotient. Do not substitute the 2-skeleton Betti vector for the full cube complex.
- Define defect/hopping operators and local moves before testing higher-group statistics.
- Define the local operator algebra before claiming a QCA.
- Separate a sheet-exchange Z₂ symmetry from higher-group or fusion-category structure.

### P2 — close the discrete Cartan programme
- Start from the exact link/coframe variation specification already in the branch `research/two-sheeted-coverings-q6`.
- Implement face holonomy variation and the differential of log on a declared branch.
- Derive a 3-cell ordered Bianchi identity.
- Define torsion from covariant coframe closure and verify independent variation.
- Only then build a cubical analogue of the linearized extended Regge complex and prove its cohomology.

### P3 — continuum and physical interpretation
- Define a refinement family and prove the relevant compactness/consistency estimates before asserting FEEC/Mosco convergence.
- Define the Lorentzian structure and reflection/positivity conditions independently.
- Treat PSU, wormhole traversability, induced gravity and SUSY as separate hypotheses with their own action, operator algebra, boundary conditions and falsifiable consequences.

## 7. Epistemic register

- **FULL_TEXT_REVIEWED:** GSR 2025; Pellis Unity Formulas 2023 (selected dependency chain); SymTFT review; Umasankar defect-line paper; Sun et al. QCA (main construction and selected appendices); Anber anomaly paper (main text and key sections).
- **PARTIAL_TEXT_REVIEWED:** Hou et al. spinal reflected entropy; Cheng et al. fermionic CFT.
- **ABSTRACT/METADATA_CHECKED:** Yang–Chen higher-group statistics; Lu–Shao reflection positivity.
- **NOT_REPRODUCED:** every new external calculation in this phase.
- **OPEN:** GSR coefficient derivation and state selection; Unity Formula geometric cell-count postulate and independence; all Q6 transfer claims until the tests above pass.

## 8. Questions for Pellis

1. In GSR, what independent variational or dynamical equation fixes the coefficients a_k and the state |Ψ⟩ before α^{-1} is evaluated?
2. Can the normalization N be fixed once by the physical Hilbert-space inner product, without absorbing it into the operator after choosing the target?
3. Which boundary-value problem fixes the spherical Bessel roots and mode multiplicities for the nested spheres?
4. In the 2023 unity formula, is the assertion “exactly N_A unit cells” an independently derived geometric result or an input adopted from the cited micro-lattice proposal?
5. Which of the proposed constant relations are algebraically independent, and which follow by substitution from definitions of α_G, l_Pl, α and N_A?
6. Can one give a held-out prediction with uncertainty that is not used to select the Pellis coefficients?

**Bottom line:** the GSR has a mathematically expressible hierarchy and operator ansatz, and Pellis's own text identifies the missing dynamical selection principle. The 2023 unity relations can be audited algebraically, but their micro-lattice premise must be treated as an explicit assumption. The 2026 literature offers strong technical tools for discrete topology and quantum operator constructions; none currently proves the full Q6/RGS/PSU unification.


## 9. Additional exact consistency check — GSR expectation bound

The GSR manuscript states that the Golden Resonance Operator has eigenvalues \(\varphi^{-n}\) with geometric decay (section 10/11; the text explicitly reiterates this at the regularization discussion). If this is the complete spectrum of the self-adjoint operator on the stated orthonormal mode basis, then for a normalized state
\[
|\Psi\rangle=\sum_n c_n|n\rangle,\qquad \sum_n|c_n|^2=1,
\]
the expectation is
\[
\langle\Psi|R|\Psi\rangle=\sum_n|c_n|^2\varphi^{-n}.
\]
Since \(0<\varphi^{-n}\le 1\) for \(n\ge0\) (and the upper bound is even smaller if indexing starts at 1), positivity and normalization imply
\[
0\le \langle R\rangle\le 1.
\]
Therefore this normalized expectation cannot equal \(\alpha^{-1}\approx137\) without an additional scale factor, a different operator spectrum, a non-normalized functional, or another explicitly defined contribution. The manuscript's permission to absorb the normalization constant into the operator is precisely where such a scale factor can enter; unless fixed independently, it is not a prediction. This bound is a direct consequence of the stated spectral values and normalization, not a numerical approximation.

This is a **conditional internal consistency objection**: it applies to the diagonal operator with the stated \(\varphi^{-n}\) spectrum and normalized state. Before issuing a definitive correction to the author, transcribe equations (112)–(130) from page images and verify that no prefactor or degeneracy sector changes the spectrum used in the expectation formula.

## 10. Additional review of the proposed variational completion

The manuscript does not stop at the abstract proposal of a variational state. In its later variational section (approximately equations 139–155), it proposes a Hamiltonian with diagonal shell energies \(\epsilon_n\), adjustable couplings \(V_{nm}\), and an optional nonlinear term. It then suggests selecting these quantities so the ground-state modal weights reproduce the Pellis coefficients; the finite toy model explicitly suggests tuning a coupling parameter to obtain the desired distribution, and the text also mentions inverse-design optimization.

This is a possible research programme, but it does not yet close the predictive gap:

- If \(V_{nm}\), degeneracy factors, penalty terms or cutoff are selected by fitting the target coefficients, the resulting state is an inverse-designed representation.
- A genuine prediction requires these quantities to be fixed from independent geometry/dynamics before the target constant is evaluated.
- The variational problem must be well-posed: specify the Hilbert space, self-adjoint Hamiltonian, domain, lower boundedness, boundary conditions, truncation limit and uniqueness/stability of the ground state.
- The model must then produce at least one held-out observable, not used to select the couplings.

This strengthens rather than weakens the earlier conclusion: Pellis himself identifies the right next steps, but the current manuscript has not yet supplied an independently fixed dynamical selection principle.



## 11. Reproducible implementation and a correction to the Unity Formula status

The executable audit is now in `audits/pellis_constant_audits.py`, with tests in `tests/test_pellis_constant_audits.py` and CI in `.github/workflows/pellis-constant-audits.yml`. Usage and assumptions are documented in `docs/PELLIS_CONSTANT_AUDITS.md`.

### GSR: convex-hull statement made explicit

Section 11 says the eigenvalues decay as \(\varphi^{-n}\) and uses a normalized modal state. For a self-adjoint diagonal operator with this spectrum and no additional scale factor,
\[
\langle R\rangle=\sum_n |c_n|^2\varphi^{-n},\qquad
|c_n|^2\geq0,\quad\sum_n|c_n|^2=1.
\]
This is a convex combination, so it lies in the convex hull of the eigenvalues. If indexing starts at zero, \(0<\langle R\rangle\leq1\); if it starts at one, the upper bound is \(\varphi^{-1}\). Thus it cannot equal the inverse fine-structure constant without an additional scale/prefactor or a different spectrum. Moreover, the phrase “any convergent φ-series” is too broad for a normalized expectation: signed coefficients or coefficients outside the probability simplex cannot be represented as \(|c_n|^2\). The script makes the spectral scale and index convention explicit rather than silently assuming them away.

This remains a conditional audit of the operator as stated in §11. Equations (112)–(117) contain a more general hierarchy over shell and harmonic labels; a complete spectral reconstruction must establish whether multiplicities or prefactors change the spectrum used in §11. The source's own text identifies the missing independent derivation of the coefficients and dynamical selection of the state (around equations 131 and the subsequent predictive criteria).

### Unity Formulas: exact dependency chain and numerical diagnostic

The source gives
\[
l_{Pl}=\sqrt{\hbar G/c^3},\quad
\alpha_G=Gm_e^2/(\hbar c),\quad
a_0=\hbar/(\alpha m_ec).
\]
Substitution yields
\[
\alpha^2\alpha_G a_0^2=\hbar G/c^3=l_{Pl}^2,
\]
so Eq. (43), \(l_{Pl}=\alpha\sqrt{\alpha_G}a_0\), is an algebraic identity under these definitions. It is not a new independent constraint.

The next step introduces the distinct micro-lattice premise: exactly \(N_A\) cells fit along the hydrogen/Bohr radius, each with separation \(2e l_{Pl}\), i.e.
\[
N_{cells}=a_0/(2e l_{Pl}).
\]
Then Eq. (44), \(4e^2\alpha^2\alpha_G N_A^2=1\), follows algebraically if \(N_A\) is identified with that geometrically defined cell count. Thus Eq. (44) is not an independent derivation of Avogadro's constant unless the cell structure and spacing are independently derived.

Using the source's CODATA-era inputs (\(\alpha=0.0072973525693\), \(G=6.67430\times10^{-11}\), \(m_e=9.1093837015\times10^{-31}\,kg\), \(\hbar=1.054571817\times10^{-34}\,J\,s\), exact \(c\), and exact SI \(N_A\)), the script obtains:
- \(\alpha_G\approx1.7518093951\times10^{-45}\);
- \(l_{Pl}\approx1.6162550239\times10^{-35}\,m\);
- \(a_0\approx5.2917721058\times10^{-11}\,m\);
- \(N_{cells}\approx6.0223607545\times10^{23}\), about \(+36.53\) ppm relative to the exact SI Avogadro constant;
- Eq. (44) left side with measured \(N_A\): \(0.9999269421\), residual \(-7.31\times10^{-5}\);
- Eq. (44) left side with \(N_{cells}=a_0/(2e l_{Pl})\): exactly 1 up to floating-point rounding, by construction.

The quoted relative standard uncertainty of \(G\) is \(2.2\times10^{-5}\), giving a G-only relative uncertainty of about \(1.1\times10^{-5}\) in \(N_{cells}\). The 36.5 ppm offset is about 3.32 times this G-only standard uncertainty. This is a diagnostic, not a complete correlated uncertainty analysis; it should be revisited with a consistent CODATA covariance treatment and the exact source-era values. It must not be presented as a decisive statistical rejection on this calculation alone.

**Status after implementation:** code-level checks are defined; CI is configured. The algebraic identity and conditional convex-hull bound are tested by unit tests. No physical model is validated and no independent experimental prediction has been established.
