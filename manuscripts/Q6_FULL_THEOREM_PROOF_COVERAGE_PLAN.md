# Complete theorem-and-law coverage plan for the RGS–PSU–PRISM–Q6 article

**Editorial control document — 4 December 2026**  
**Target manuscript:** \`manuscripts/Q6_DISCRETE_CALCULUS_AND_ESTABLISHED_LAWS.md\`  
**Primary repository:** \`fabianleonaressi95/theorem\`  
**Companion repository:** \`fabianleonaressi95/rgs-qlg-quaternion-bridge\`

## 1. Editorial decision

The current 1,469-line Q6 article (version 0.7) is a **proof-bearing partial draft**, not a complete theorem paper or publication-ready manuscript. It is not the complete theorem paper and must not be submitted or described as one. Its present role is to establish a conservative narrative and prevent unsupported physical claims.

The complete work must collect every theorem, lemma, proposition, exact law, and standard mathematical/physical identity that is **logically necessary for the declared unified construction**, and put its statement and proof in the manuscript. The current cross-repository ledger separately enumerates 311 live primary theorem files, the companion formal suite S01–S51, and the 14-entry overlapping catalogue. A hyperlink to a source card is provenance, not a substitute for a proof.

This does **not** mean copying all unrelated records from the 284-card \`theorems/\` directory into one paper. The inclusion criterion is the dependency closure of the paper's declared mathematical objects and claims. Every inventoried record must nevertheless receive an explicit disposition:

- **Core theorem:** full statement, hypotheses, proof, corollaries and limitations in the main text or a self-contained appendix.
- **Standard law used:** precise convention and hypotheses, derivation or a complete cited standard proof where appropriate, and a proof of how it applies to the model.
- **Exact finite certificate:** exact input, integer/rational construction, certificate and verification argument; numerical residuals are supplemental only.
- **Numerical result:** method, data, precision, seed, tolerance, artifact and reproducibility instructions; never relabelled as a theorem.
- **Conditional/candidate/open bridge:** state the conditional proposition or conjecture, identify the missing implication, and do not use it as a proved premise.
- **Independent/out of scope:** preserve the record and explain why it is not in the dependency closure of this article; it remains available for a separate paper.

No theorem identifier is to be renumbered, merged with a different result, or silently upgraded. Reused display IDs with distinct canonical filenames remain distinct records.

## 2. Two-repository source of truth

### 2.1 Primary theorem repository

The current primary inventory contains **284 Markdown records under \`theorems/\`**. The generated \`docs/THEOREM_MASTER_REGISTER.md\` is an index, not a proof source and not an author-certified epistemic classification. The individual theorem cards, their proof files, exact certificates, tests and source data control.

Mandatory primary source maps:

- \`docs/THEOREM_MASTER_REGISTER.md\`
- \`docs/THEOREM_MASTER_REGISTER.csv\`
- \`foundations/ESTABLISHED_AND_RGS_LAW_CATALOGUE.md\`
- \`docs/UNIFIED_THEOREM_DEPENDENCY_GRAPH.md\`
- \`research/UNIFIED_PROGRAM_27_CHAPTER_CROSSWALK_2026-11-24.md\`
- \`monographs/RGS_PSU_PRISM_Q6_QLG_MONOGRAPH_27_CHAPTERS.md\`
- \`docs/UNIFIED_THEOREM_EDGES.json\` and the proof/audit files named by each theorem card.

The older 239-record crosswalk snapshot is not the current inventory. The inventory reconciliation and current register must be rerun before the final coverage table is frozen.

### 2.2 Companion quaternion/QLG repository

The companion repository is not merely an implementation appendix. Its formal catalogue and proof suite contain independent statements and prerequisites that must be reconciled with the primary theorem cards.

Mandatory companion sources:

- \`docs/MASTER_CATALOGUE_LAWS_THEOREMS.md\` — 14 stable catalogue entries.
- \`docs/MASTER_CATALOGUE_PHASE6_10_ADDENDUM.md\` — Q6–Dirac–Wilson–overlap statements.
- \`docs/INTEGRATED_MATHEMATICAL_SUITE_FORMALIZATION_2026-11-25.md\` — formal suite S01–S51.
- \`docs/UNIFIED_THEOREM_DEPENDENCY_GRAPH.md\` and \`UNIFIED_THEOREM_EDGES.json\`.
- The canonical source modules, proof notes, exact outputs and tests named by those entries.

The cross-repository graph explicitly distinguishes proof dependency from implementation, comparison, thematic indexing and open-obligation arrows. Only a reviewed proof-dependency edge may be used in a proof chain.

## 3. Complete architecture of the paper

The final paper preserves the canonical 27-chapter architecture. The paper may compress narrative chapters, but it may not drop a theorem needed by a later derivation. The following is the minimum coverage map; the final theorem IDs must be resolved from the live register and each source card.

| Canonical chapter | Required theorem/law families | Required proof content / status boundary |
|---|---|---|
| 1. RGS–PSU–PRISM–Q6 architecture | Definitions of Q6, RGS seed, PSU variables, PRISM product, QLG spinorial sector; source/target maps | Define each state space and map. Prove only the finite identities actually supplied. Keep the common action and physical identification open until derived. |
| 2. Boolean cube Q6 | T015–T020, T069, T071, T108; companion S05–S06 and Q6-SP-002 | Prove counts, parity bipartition, Walsh basis, adjacency/Laplacian spectrum, heat trace and spectral zeta formula under the combinatorial normalization. |
| 3. Cubical 2-skeleton and Anti-Twin | T055, T060, T062, T068, T069, T071, T116, T117 and relevant T143 records; S07–S10, Q6-CX-001 | Prove incidence identities, oriented boundary maps, ranks/Betti numbers from exact certificates, antipodal chain-map identities and distinctions among graph cycles, filled-complex homology and closed cochains. |
| 4. Trigrams, bit coding and Kathara | T060, T062, T116, T117; S21–S26 and TSMR coding records | Prove encoding bijections and chain-map identities. State the degeneracy of Gate C and the exact scope/open gates of Gate D; do not identify Q3 and Q6 constructions without a map. |
| 5. Q6 cohomology and Hodge | T015–T020, T048, T055, T062, T071, T102, T108, T114–T117; FEEC and Whitney audits; S09, S17–S18, S28 | Prove finite Hodge decomposition for declared positive masses, commuting maps, and any exact mass identities. Give separate proof obligations for compactness, Mosco and spectral convergence. |
| 6. SU(2), SU(3), links and gauge covariance | T013, T014, T020, T049A–T049D, T063, T064, T118, T121, T123; S01–S04, S19–S20 | Prove quaternion group facts, SU(2) double cover, intertwiner statements under irreducibility, link transformation laws, operator covariance and color-singlet invariance. Do not infer a Yang–Mills measure from covariance alone. |
| 7. Q6–D5 integer quotient and Wilson fibres | T002–T009; Q6-D5 exact integer certificates; companion catalogue | Prove integer kernel saturation, Smith invariants, quotient and annihilator-torus dimensions from the actual matrices. State the exact fibre sum and normalization. |
| 8. Wilson, Bergman and Hua | T002–T009; Bessel bounds, Skellam identity, Fourier–Haar identity, atomic-marginal no-go and weak-limit criteria | Prove each identity with its measure, normalization and integrability assumptions. Keep the Wilson-to-Bergman implication conditional on the required push-forward and weak-convergence hypotheses. |
| 9. Clifford, Dirac and Nielsen–Ninomiya | T014–T020, T049C–T049D, T114, T115, T118, T123; RGS-GEO-003, RGS-DIRAC-005, RGS-WILSON-006/007, DK-Q6-010, OVERLAP-GW-011/012 | Prove the Clifford relation from an invertible coframe with fixed signature, finite Dirac–Kähler identities, gauge covariance, Wilson convention and finite Ginsparg–Wilson identity. Locality and continuum/doubling claims remain separately gated. |
| 10. Binary icosahedral group and Poincaré quotient | T021–T027, T032–T036, T045, T063, T121, T123; S03–S04, S47 | Include exact group/representation definitions, character and projector calculations, and proofs for the specific scalar/spinorial sectors claimed. Do not conflate scalar, spinorial, equivariant-bundle and Rumin spectra. |
| 11. Rumin complex, torsion and determinants | T010, T021–T046 (resolve duplicate identifiers by filename) | Prove the complex, equivariance, harmonic decomposition, kernels, zeta continuation and determinant/finite-part formulae in dependency order. A multiplicity table alone is not an analytic-torsion proof. |
| 12. Quaternions and intertwiners | T063, T064, T049C–T049D, T118, T138, T142–T143; S01–S04, S48–S51 | Prove quaternionic identities and SU(2)→SO(3); prove each intertwiner under its actual representation/domain assumptions. Distinguish linear from antilinear maps and spatial rotations from Lorentz boosts. |
| 13. RGS 188D reconstruction | RGS data lineage, K0 provenance, constraint Jacobian, tangent/normal decomposition, Oh representations and T1u/T2u sectors | Give exact source hashes, coordinate conventions and algebraic rank proof where possible; report floating-point eigenvectors and residuals as numerical. Do not infer physical modes from labels alone. |
| 14. PSU, Anti-Twin and Lorentz symmetry | T068–T073, T103–T107, T113D–T113F, T118, T123, T142–T143D; relevant S10, S48–S51 | Prove finite involution/commutation identities. Treat two-sheet spacetime, Lorentz invariance, Q-ball and wormhole identifications as open unless a metric/action-preserving map is proved. |
| 15. PRISM product graph | T048, T073, T112–T113F, T125–T127; S29–S38 | Prove product counts/spectra and restricted embedding/winding obstructions with exact hypotheses. Preserve the distinction between the original five-factor PRISM, the A5 root-Cayley alternative and arbitrary path-valued maps. |
| 16. Krist-All | T056–T058, T139 and source-specific class/geometry records | Prove exact permutation/similarity statements; separate recovered source geometry, numerical coordinate fits and open physical interpretation. |
| 17. FEEC, de Rham and curved geometry | T068, T070, T079–T082, T091–T097, T133–T136; FEEC/Whitney records and tests | Prove commuting diagrams and variational identities with explicit masses and maps. Derive barycentric gradient, moment and resistance identities from definitions. State the exact refinement level and whether the claim is algebraic or numerical. |
| 18. Golden and supergolden refinements | T078, T081–T084, T112, S009–S010 and relevant exact number-theory records | Prove algebraic identities for φ, ψ, eta/zeta/Gamma/Beta only under stated transformations. Separate exact number theory from fitted scaling or physical constants. |
| 19. Mosco and continuum limit | T017–T020, T048, T073, T079, T133–T135; companion S17–S18 and MOSCO-TORUS-009 | Reproduce the flat benchmark theorem and its hypotheses. Present the curved Ellis–RGS/Q6 Mosco result as open until liminf, recovery, common Hilbert reconstruction, uniform bounds and compactness are proved. |
| 20. Einstein–Cartan and Weyssenhoff fluid | T091, T113A–T113F, T115, T125–T127; standard Cartan/Noether/Bianchi laws | Derive curvature, torsion, spin source, conservation identities and variations from one explicitly specified action. Mark model-specific constitutive laws as conditional. |
| 21. Teleparallelism and scalar–torsion actions | T115, T052 and relevant torsion/coframe records | State conventions for coframe, independent connection, torsion, curvature and boundary terms. Include full variation, not only scalar variation; distinguish teleparallel identity from a dynamical equivalence claim. |
| 22. QLG spinorial interface | T049A–T049D, T113D–T113F, T114–T123; quaternion companion suite | Prove spin representation, connection action, Dirac intertwining and axial-current identities under explicit domains. Spinorial continuum convergence remains open. |
| 23. QAT and topological light | T118, T137, T142–T143; relevant QAT and spectral records | Prove finite topology/operator statements. Treat photon/light interpretation and holographic identification as hypotheses absent a derived observable map and dynamics. |
| 24. Wormholes and stability | Ellis benchmark identities, RGS–PSU BVP records, T169–T170 and related open-problem files | Derive throat regularity, field equations, energy conditions and stability from a declared action. Keep numerical BVP solutions separate from analytic existence/stability proofs. |
| 25. Spin glass and cellular dynamics | T069, T072, T078, T099–T108, T110–T113, T131–T132; S45–S46 | Prove detailed balance and finite OU Green–Kubo identities under stability assumptions. Separate algorithmic Monte Carlo time from physical time and empirical correlators from transport coefficients. |
| 26. Synchronization, hysteresis and applications | T076, T078–T082, T091–T097, T100–T110, T112–T113, T125–T136 | Include only derivations that are part of the claimed bridge; state constitutive assumptions, boundary conditions and calibrated data. Engineering validations remain empirical. |
| 27. Unified theory and closure | T091–T109 and cross-cutting theorem dependency graph; S50–S51 | Prove the interfaces, not just the sector theorems: define source/target/map/property for every bridge. Give an explicit dependency DAG and list every missing edge. |

## 4. Companion formal suite S01–S51: mandatory reconciliation

All 51 companion records must appear in the coverage ledger. They are not all automatically main-text theorems: each is either reproduced with proof, used as a standard prerequisite, recorded as a finite/numerical result, or excluded with an explicit reason.

| ID range | Topic | Required treatment |
|---|---|---|
| S01–S04 | Hamilton quaternions; SU(2) double cover; binary icosahedral group; Schur/intertwiners | Full proofs with group and irreducibility hypotheses |
| S05–S10 | Q6 graph; Walsh spectrum; square complex; homology; weighted Hodge; antipodal involution | Full finite proofs and exact rank/orientation certificates |
| S11–S18 | RGS seed; Oh; metrics; pullback rank; graph FEM; curved mesh; flat Mosco; curved Mosco | Proofs for algebraic statements; provenance/numerical classification for seed/metric; curved Mosco explicitly open |
| S19–S22 | qutrit chain; gauge-covariant embedding; switching networks; trigram/hexagram encoding | Finite model definitions and exact covariance/encoding proofs; numerical spectra labelled |
| S23–S28 | Kathara transcription/chain complex; Krystal Spiral; chain-map gates; barycentric quadrature; dyadic subdivision | Full conditional/exact proofs, including degeneracy and orientation caveats |
| S29–S38 | Five-factor obstruction; cubical fold; winding obstruction; path-valued homology; A6 equivariance; exterior-square target; A5 Cayley graph and spectrum/gap | Full proofs with the exact map class, target action and normalization; global minimum certificate required for gap limit |
| S39–S44 | De Aquino threshold; pentagon normalization; shear derivative; inverse-square link weight; metric plaquette response; two-sheet matter energy | Prove algebraic/conditional statements; identify physical bridge as candidate where not derived |
| S45–S46 | Gibbs detailed balance; finite OU Green–Kubo | Full proof under detailed-balance/stability and covariance hypotheses; keep estimates numerical |
| S47–S51 | Scalar S3/2I spectrum; two-sheet self-adjoint operators; D6 channel; bridge discipline; triplet degeneracy | Full representation/operator proofs under domain assumptions; retain candidate/open labels for physical selection and Lorentzian/spinorial bridge |

## 5. Companion catalogue and Phase 6–10 addendum

The 14 stable catalogue entries are individually reconciled. The current register includes:

- Q6-CX-001 — Q6 cellular complex and incidence.
- Q6-SP-002 — hypercube Laplacian spectrum.
- RGS-GEO-003 — curved Clifford field from coframe.
- RGS-SPIN-004 — polar SO(3)-to-SU(2) edge lift.
- RGS-DIRAC-005 — spatial discrete Dirac operator.
- RGS-WILSON-006 — covariant Wilson graph Laplacian.
- RGS-WILSON-007 — Euclidean Wilson convention correction.
- WILSON-SCALE-008 — Wilson scaling window.
- MOSCO-TORUS-009 — flat periodic-torus Mosco prototype.
- DK-Q6-010 — combinatorial Dirac–Kähler operator.
- OVERLAP-GW-011 — finite overlap Ginsparg–Wilson identity.
- OVERLAP-LOC-012 — finite overlap locality diagnostics.
- THERM-MOB-013 — finite Möbius spectral thermodynamics.
- WEILER-EQV-014 — geometric equivariance constraints.

The article must reproduce proofs for the proven finite/algebraic statements and state exact hypotheses. For numeric/model/open entries it must report the construction and evidence class without converting them into theorems. In particular, overlap locality on a refinement family and curved RGS–Q6 Mosco convergence remain open in the companion addendum.

## 6. Established laws that must be derived into the model

The law catalogue \`foundations/ESTABLISHED_AND_RGS_LAW_CATALOGUE.md\` is the authoritative cross-cutting law map. The final paper must not merely list famous equations; it must show where each enters and derive the discrete form or explain why it is not yet available.

At minimum, audit the following families against the live catalogue and primary references:

1. **Algebra and geometry:** quaternion norm/multiplication, SU(2) double cover of SO(3), Schur's lemma, Clifford relations, representation restriction and Reynolds projectors.
2. **Discrete topology:** boundary-of-boundary, chain maps/homotopies, cellular homology, Euler–Poincaré, discrete Stokes, de Rham/FEEC commuting diagrams.
3. **Metric analysis:** positive mass matrices, adjoints, Hodge decomposition, Rayleigh quotient, spectral theorem, variational min–max, Mosco convergence and resolvent convergence.
4. **Gauge theory:** local gauge covariance, link/plaquette holonomy, Wilson action, Bianchi identity, Noether identities and Gauss constraints. SU(3) colour and SU(3) flavour must remain distinct.
5. **Spin and gravity:** Cartan structure equations, curvature/torsion, Bianchi identities, tetrad variation, Einstein–Cartan and teleparallel boundary identities; all sign and normalization conventions must be explicit.
6. **Statistical mechanics and transport:** Gibbs detailed balance, fluctuation–dissipation theorem, Green–Kubo, OU covariance and Wick contractions. Algorithmic Monte Carlo time is not physical time.
7. **Wilson/D5 analysis:** Bessel Fourier expansion, integer-lattice saturation/SNF, Pontryagin duality, Haar integration, Skellam law, factorial tail bounds and weak-convergence criteria.
8. **Spectral geometry:** heat trace, zeta regularization, Molien/Reynolds formulas, Rumin complex and analytic torsion, with separate scalar and spinorial sectors.
9. **Induced gravity and SUSY:** Sakharov heat-kernel expansion, supertrace cancellations and graded symmetry algebra. These must be derived for a specified fluctuation operator, field content, regulator and boundary conditions; otherwise they remain open research questions.
10. **Morphodynamics and constitutive mechanics:** barycentric moments, gradient/barycentre dualities, Frank–Burgers composition, Morandotti variational identities, hysteresis and Green–Kubo bridges, each with its exact domain and constitutive assumptions.

The catalogue contains rejected, blocked and speculative claims as well. They are to be included in a short “non-theorems and excluded claims” table where needed to prevent accidental reuse, not promoted to the proved theorem chain.

## 7. Proof format required for every included result

Every included theorem/lemma/proposition must use the following structure.

1. **Canonical ID and source:** exact ID, canonical filename, repository, commit or immutable source revision.
2. **Statement:** self-contained mathematical statement with all symbols defined.
3. **Hypotheses:** dimensions, field/ring, topology, orientation, metric, boundary conditions, regularity, group action, normalization and nondegeneracy assumptions.
4. **Dependencies:** only genuine logical prerequisites, each labelled by relation type.
5. **Proof:** complete derivation, not “see code”, not a numerical residual, and not an unexplained assertion that it follows from a known theorem.
6. **Exact certificate:** where finite integer/rational claims are involved, include the matrix convention and certificate or a compact reproducible certificate.
7. **Numerical supplement:** if applicable, separate algorithm, seed, precision, tolerance, raw artifact and test from the proof.
8. **Corollaries:** state precisely what follows and what does not.
9. **Failure modes/non-conclusions:** counterexamples, missing hypotheses and forbidden physical inferences.
10. **Reproducibility:** source script, test, data and workflow artifact.

A proof may invoke a standard theorem, but must state the theorem, verify its hypotheses for the present objects, and cite a primary source. A source card or passing CI test is never itself a proof.

## 8. Dependency-closure and coverage protocol

The final editorial pass must produce a machine-readable table with one row per theorem card (all 311 live primary records), each of the 14 companion catalogue entries, and S01–S51. Required columns:

\`record_id, repository, canonical_path, chapter, mathematical_object, status_reviewed, disposition, proof_location, dependency_ids, exact_certificate, numerical_artifact, unresolved_hypotheses, reviewer_note\`.

Rules:

- Every record gets a disposition; no record silently disappears.
- Every theorem used in the paper has a complete proof in the body or appendices.
- Every proof dependency is acyclic and has a source-to-claim trace.
- A numerical theorem card is not promoted by a prose rewrite.
- Duplicate human-readable IDs are disambiguated by canonical path and object, not overwritten.
- The current 27-chapter crosswalk is updated from the live tree; historical snapshots are retained as provenance.
- The 14 companion catalogue entries and all 51 formal-suite records are reconciled one by one.
- The theorem register's machine-derived statuses are reviewed against each original card before they are quoted in the manuscript.
- The paper's appendices contain the actual derivations. The register and repository links serve as provenance and reproducibility references only.

## 9. Planned manuscript structure

**Main text**
1. Scope, objects, conventions and evidence policy.
2. Q6/RGS/PRISM finite geometry and exact topology.
3. Quaternionic, Clifford and representation-theoretic foundations.
4. Discrete de Rham, Hodge, Whitney and FEEC.
5. Gauge links, Wilson operators and Q6-D5 fibre quotient.
6. Vesica, barycentres, gradients, anisotropy and morphodynamic laws.
7. Independent coframe/connection, curvature, torsion and variational equations.
8. Spectral, statistical and Green–Kubo sectors.
9. Proposed Lorentzian/PSU–Anti-Twin, Q-ball and induced-gravity interfaces, clearly marked conditional/open.
10. Dependency theorem and precise statement of what is proved.

**Proof appendices**
- A. Q6 incidence, homology, Walsh spectrum and Anti-Twin chain maps.
- B. Quaternion, SU(2), SO(3), 2I, Clifford and representation proofs.
- C. FEEC/Whitney commuting maps, mass identities, codifferential defect and energy identities.
- D. Vesica/two-circle, barycentric moments, gradient laws and exact finite geometry.
- E. Gauge covariance, plaquette holonomy, Dirac–Kähler, Wilson and overlap identities.
- F. Q6-D5 integer quotient, SNF, Bessel, Fourier–Haar, Skellam and tail bounds.
- G. Cartan coframe/connection variation, torsion, curvature and Bianchi identities.
- H. Rumin/2I spectral projectors, zeta and determinant proofs.
- I. PRISM/A5, golden/supergolden and transfer-operator identities.
- J. OU, FDT, Green–Kubo and Gibbs detailed-balance proofs.
- K. Theorem-by-theorem proof dependency DAG and complete coverage ledger.
- L. Open problems, counterexamples and excluded physical claims.

The manuscript will be longer than a conventional short article if the complete proof corpus is retained. A journal submission may later split it into a coherent series, but no proof is to be dropped merely to meet a page limit.

## 10. Current state and release gate

At the present PR snapshot:

- The 1,469-line Q6 article (version 0.7, Appendices A–I) is a proof-bearing partial synthesis; it does **not** yet contain the complete dependency closure or complete proofs for all required records.
- The live primary theorem tree has 311 Markdown records. The register rebuild branch now indexes all 311 with one CSV schema/header and exact Markdown/CSV path parity; the original main register had 284 unique paths. The older crosswalk/graph snapshots index 239/280 and remain historical.
- The companion formal suite has 51 records and the stable companion catalogue has 14 entries.
- The primary and companion repositories already contain distinct exact proofs, conditional derivations, numerical audits and open gates. They must be preserved and cross-linked without collapsing their epistemic categories.
- The general Whitney-defect comparison reported on 4 December 2026 (mass-induced norm, rank and perturbed energy identity) is pending independent integration and must not be asserted as a theorem until its source branch, tests and reproducible artifacts are reviewed.
- Sakharov/SUSY, curved Mosco, Lorentzian 4-complex, spinorial continuum limit, and PSU–Anti-Twin physical dynamics remain open unless the corresponding proof obligations are actually discharged.

**Release criterion:** the paper is not called complete, submitted, or publication-ready until the coverage ledger has no unclassified required records, every included theorem has its proof in the manuscript, every standard law has a verified application derivation, and every open/candidate/numerical result is labelled accurately.


## 11. Proof extraction progress — first exact tranche

The preliminary article now contains actual self-contained proofs in:

- **Appendix A.1:** Q6 counts, parity bipartition, Walsh eigenbasis and combinatorial Laplacian spectrum; heat trace and finite spectral zeta corollary.
- **Appendix A.2:** 240 square count and \(B_1B_2=0\).
- **Appendix A.3:** induction proof that elementary square boundaries generate the full integral graph cycle lattice; ranks and \((\beta_0,\beta_1,\beta_2)=(1,0,111)\) for the square-filled 2-skeleton.
- **Appendix A.4:** weighted finite-dimensional Hodge decomposition and harmonic/cohomology isomorphism.
- **Appendix A.5:** cellular complement/Anti-Twin chain involution, with its finite scope explicitly delimited.
- **Appendix B.1–B.3:** unit quaternion group, \(SU(2)\to SO(3)\) double cover and order-120 binary icosahedral preimage.
- **Appendix B.2:** Schur's lemma in the precise finite-dimensional complex irreducible form used by the intertwiners.
- **Appendix B.3:** curved Clifford relation induced by an invertible coframe.

These are the first completed proof blocks, not evidence that the whole 27-chapter theorem closure is complete. Their source statements are to be cross-checked against the corresponding canonical cards and companion S01–S10 before final acceptance. The remaining proof tranches are: exact FEEC/Whitney identities and mass/energy relations; Vesica/barycentric/gradient laws; gauge/Dirac/Wilson/overlap; integer Q6-D5/SNF/Bessel/Fourier–Haar; 2I/Rumin/zeta/determinants; Cartan/Einstein–Cartan/teleparallel variations; PRISM/A5/supergolden; OU/FDT/Green–Kubo; and the full cross-sector dependency theorem.

**Review note:** the manuscript's proof text is authored derivation. It must still be checked line-by-line against source conventions, exact orientation choices, and the canonical theorem cards. No CI or formal proof-assistant verification is claimed by this documentation change.


## 12. Proof extraction progress — Vesica, barycentric and Maxwell/Sakharov tranche

A second self-contained tranche has been added to the article:

- **Appendix C.1 (T137):** equal-circle Vesica chord, perimeter, area and regular-hexagon short diagonal.
- **Appendix C.2 (T098):** paired equilateral triangles, reflected barycentres, divergence-theorem mean gradient and reflection covariance.
- **Appendix C.3 (T068–T070):** Dirichlet normalization/moments, weighted barycentre/covariance and the quadratic Taylor rule with cubic remainder.
- **Appendix C.4 (T130):** affine exactness of the Q6 least-squares gradient, moment-origin shift, positive local resistance and Schur-complement dissipation.
- **Appendix C.5 (T001, T010–T011):** Liouville volume preservation and the distinct mathematical origins of (1/2); T010/T011 are treated as duplicate formulations, and the PSU para-Kähler application remains conditional.
- **Appendix D.1 (S007):** exact (R_{ijkl}F_{ij}F_{kl}=0) obstruction and the restricted (A_4) intertwiner boundary.
- **Appendices D.2–D.3 (T102):** finite cubical supersymmetric algebra and McKean–Singer supertrace, with a precise boundary around Sakharov-induced gravity.

This tranche deliberately does not promote the candidate Maxwell constitutive response, the Q6-to-STF map, the PSU para-Kähler realization, or the continuum Sakharov coefficients to proved results.


## 13. Proof extraction progress — Cartan covariance and controlled EC variation

The article now also includes:

- **Appendix D.4:** direct proof of finite local-Lorentz covariance for link holonomy and transported coframe closure, including the exact-coframe zero-torsion check. Curvature and torsion are kept as separate observables.
- **Appendix E.1:** determinant/coframe variation of the Einstein–Cartan axial contact term under the explicit fixed-local-state prescription. The result is deliberately labelled as the explicit contact contribution, not the complete on-shell Dirac stress tensor or a cosmological equation of state.

The independent-connection Cartan equation, full Dirac-plus-contact variation, discrete action variation, 3-cell Bianchi identities, throat matching, and continuum convergence remain separate obligations. The companion EC source fixes conventions \\(\\eta=(-+++)\\), \\(\\kappa=8\\pi G\\), and the axial-current normalization; no coefficient is imported without those conventions.


## 14. Proof extraction progress — FEEC, discrete gauge and curved Whitney

Added Appendix F to the article:

- **F.1 (T055):** exact integer parent-to-child subdivision chain maps and fine-cell counts for the canonical midpoint refinement.
- **F.2 (T090):** exact nodal/edge gauge invariance from (B_1B_2=0), plus the finite-dimensional phase and connection gradients of the quadratic Whitney energy.
- **F.3 (T157–T162):** exact curvature-defect composition for the link-covariant derivative sequence, together with a source-faithful account of the interior-transport masses and refinement diagnostics.

The status boundary is explicit: T157's composition identity is algebraic; T158 mass quadrature, T159 spectral stabilization, T160 finite-difference commutator and T162 near-first-order decay are numerical evidence. None is promoted to a uniform curved-FEEC estimate, commuting projection, Mosco convergence or spectral limit.


## 15. Proof extraction progress — Vesica/Anti-Twin six-state bridge

Appendix C now also contains:

- **C.6 (T142):** exact six-point hexagon coordinate operators, antipodal projectors, anticommutation and rank-3/rank-2 mixing blocks.
- **C.7 (T143):** the six-state isometry into the 64-dimensional Q6 vertex space, conditional intertwining under the archive-documented (g\mapsto g\oplus7) involution, and the zero-extension identity with the rank-six image projector.
- **C.8 (T069):** finite law of total covariance and Walsh action under a specified bit-flip mask, explicitly distinguishing the canonical graph antipode (\oplus63) from the RGS coordinate inversion (\oplus7).

The archived extraction of (g\mapsto g\oplus7) from the RGS coordinate matrices is still not independently replayed here. The paper therefore states the embedding theorem conditionally on that documented convention, rather than upgrading the archive claim.


## 16. Proof extraction progress — Q6–D5 Wilson fibre and Bergman boundary

Appendix G now contains:

- **G.1 (T005):** absolute convergence and positivity of the Wilson fibre sum, with the exact Fourier–Haar representation on the 68-torus annihilator.
- **G.2 (T006):** Pontryagin-dual proof that quotienting by the 63-dimensional vertex gauge subgroup yields an effective 5-torus, with character lattice (Z_1/Lcongmathbb Z^5).
- **G.3 (T007):** exact gauge-averaged Fourier series and grouping by fibre classes.
- **G.4 (T002):** the D5 Bergman determinant and volume density (N^{-5}), with its normalization separated from Liouville volume.
- **G.5 (T003, T008):** the finite-scale atomic-versus-absolutely-continuous no-go and a quantitative sufficient weak-convergence criterion.
- **G.6 (T009):** the conditional rank-five Gaussian quotient form and the distinction between an integer theta sum and its continuous Gaussian approximation.
- **G.7 (T001):** the fixed-spatial-lattice temporal Wilson strong limit, explicitly not a spatial continuum limit.

The Wilson-to-Bergman identification remains open: no map/refinement family, tightness, derived push-forward density or proof of the required cell-mass convergence has been supplied. The finite-coupling positive-support theorem also excludes a hard cutoff at finite \\(\\beta>0\\).


## 17. Proof extraction progress — Lorentzian 4-complex, spin lift and topology obstruction

Appendix H incorporates the newly discovered live theorem records that were absent from the generated register:

- **H.1 (T161):** exact golden cut-and-project zonotope/Minkowski-sum identity; the 32/60/30 rhombic-triacontahedron count is conditional on the numerically checked general-position property. The IVM/FCC frame is kept as a distinct (O_h) sector.
- **H.2 (T163):** explicit (6D\to4D) row-orthonormal projection with the declared internal-time choice, plus the exact 60/160 cell counts and threefold codimension-one incidence. The carrier is branched, not a 4-manifold.
- **H.3 (T166, T170):** exact local vertex-link (H_3=\mathbb Z^5) obstruction and global (H_4=\mathbb Z^{11}) obstruction. No connected compact 4-manifold can preserve the raw 4-skeleton homotopy type.
- **H.4 (T167–T168):** distinct 4D handlebody thickening of the square 2-skeleton, with deterministic square attaching words but noncanonical framings; it does not carry the 160/60 higher cells automatically.
- **H.5 (T147–T148, T165):** finite Spin(6) Clifford/chirality identities, the (SL(2,\mathbb C)\to SO^+(1,3)) double cover, and the exact two-sheet right/left lock projector; physical gauge dynamics remain conditional.
- **H.6 (T149, T016):** exact bare Q6 graph-Dirac spectrum with no low-energy cone, and the correct Nielsen–Ninomiya boundary for finite graphs.
- **H.7 (T169):** explicit finite (SL(2,\mathbb C)) Cartan-link ansatz and gauge-covariant face curvature/torsion observables; Bianchi residuals are numerical checks, not a variational equation.

A live coverage ledger has been added. Direct tree reconciliation found **311 Markdown files**. The original generated master register contained 284 unique paths; the rebuild branch now contains all 311 paths. The older 239-path crosswalk and 280-node dependency-graph snapshots remain historical. The register gap is closed on the rebuild branch; the 27-chapter mathematical dependency map still requires card-level reconciliation.


## 18. Additional Lorentzian geometry and 4D gradient identities

Appendix H now also records:

- **H.1A (T146):** the six normalized golden icosahedral axes, 64 signed-vector realization, exact antipodal relation, edge-chord length and fixed XOR-53 cut-and-project column identity. Distinctness/radial-shell counts remain finite audits; the 64-tetrahedron IVM identification remains open.
- **H.2A (T162–T163):** exact affine-patch reproduction by the six-neighbour 4D gradient and volume-averaged (P_1) gradient, plus the uniform 4-simplex covariance (1/30\sum_i(X_i-c)(X_i-c)^T). Non-affine mismatch is kept numerical.
- The (SL(2,\mathbb C)) double-cover argument is stated through determinant preservation, its ({\pm I}) kernel and the Lie-algebra isomorphism to (mathfrak{so}(1,3)).

The ledger now maps the newly discovered T146–T170 records to the appropriate appendices or explicitly marks them pending/conditional. This is not yet a full source-by-source proof audit of all 311 files.


## 19. Cross-repository reconciliation — companion QLG/RGS repository included

The coverage is not limited to `fabianleonaressi95/theorem`. The companion `fabianleonaressi95/rgs-qlg-quaternion-bridge` has been re-read at main commit `7842c60ff2cf6ce5554fe6d6c528355545293489`. Its three distinct layers are now included in [Q6_CROSS_REPOSITORY_COVERAGE_LEDGER.md](Q6_CROSS_REPOSITORY_COVERAGE_LEDGER.md):

1. **S01–S51:** 51 formal records in `docs/INTEGRATED_MATHEMATICAL_SUITE_FORMALIZATION_2026-11-25.md`, cross-checked against the 51-row `docs/51_STEP_EVIDENCE_MATRIX_2026-11-26.md`. The ledger retains each record's source status, implementation, exact test path, artifact and next obligation.
2. **14-entry master catalogue:** the 14 stable IDs in `results/catalogue/laws_theorems_registry.json`, with the general catalogue and Phase 6–10 addendum as human-readable sources. These are overlapping summaries, not 14 extra independent theorems.
3. **Unified graph v5:** 420 nodes / 804 edges at the 27-November snapshot. Its 284 primary theorem count is stale relative to the 4-December live primary tree (311); its 306 declared dependency edges remain explicitly provisional, with 101 ambiguous and 3 unresolved display-ID tokens. No provisional arrow is upgraded to a proof dependency.

The companion suite's exact status boundaries are preserved: S18 curved Mosco is open; S37 general-modulus gap is open; S39's A5 bridge is candidate/open; S48 operator domain is conditional; S50 physical maps remain open; S51 triplet degeneracy is conditional. Tests are evidence of implementation properties only.

The original primary register had 284 unique paths against 311 live theorem files. The rebuild branch now includes the 27 previously absent paths. The companion dependency graph and 27-chapter map still require reconciliation before final release. The full article dependency closure must be decided by mathematical inspection, not by filename, topic hub or graph arrow.


## 20. Generated register integrity defect

A line/schema audit found the original primary register files were concatenated snapshots: Markdown 564 rows / 284 unique paths; CSV two headers (18-column legacy plus 19-column current) and 564 data rows / 284 unique paths. The rebuild branch replaces both generated outputs with a single 19-column CSV header and 311 rows. Post-generation checks verified 311 unique paths in both CSV and Markdown and exact path-set parity. The 27 added rows use the existing heuristic classifier; no epistemic status was upgraded. The mathematical dependency-closure audit remains a separate release gate.


## 21. Companion suite proof tranche — S14, S17 and S46

Appendix I now transcribes three results from the companion QLG/RGS formal suite:

- **S14 / I.1:** exact rank bound for the pullback Gram matrix of any (Q6\to\mathbb R^3) seed; it is positive semidefinite but has rank at most three, so it cannot be a nondegenerate six-dimensional metric.
- **S17 / I.2:** complete Mosco M1 weak-liminf and M2 strong-recovery argument for the flat periodic Freudenthal P1 family in a common (L^2) space. This remains a flat reference theorem only; the curved RGS-Q6 transfer is explicitly open.
- **S46 / I.3:** basis-independent spectral-projector formula for the finite OU relaxation correlation and exact zero-mode convergence criterion. The source's PSD assumptions alone do not prove stationarity; the manuscript now separately requires the OU Lyapunov equation (A\Sigma+\Sigma A=BB^T) before a stationary-process interpretation, and leaves physical viscosity open.

S47's (S^3/2I) scalar spectrum, S48 operator-domain result and S49–S51 D6 symmetry results are deliberately not promoted by the group-order or sheet-projector appendices; their complete derivations and hypotheses remain separate.


## 22. Register regeneration completed on branch

The primary register rebuild branch `fix/regenerate-theorem-register-2026-12-05` was constructed from main commit `ce9d49c101b80774f4dd7f75b00761f83a56c5da`. It adds the 27 live theorem cards absent from the prior register and regenerates both generated outputs. Verified branch postconditions: one CSV header, 311 CSV rows, 311 unique CSV paths, 311 unique Markdown paths, and exact path-set parity. The generated heuristic statuses are not author-certified and do not alter proof classifications. Main remains unchanged until review and merge of the dedicated PR.

Official workflow run #94 for this branch completed successfully. The generator reported `rows=311`, and `check_theorem_register.py` reported `cards=311 rows=311`, `errors=0`, `warnings=73`. The warnings are source-reference and duplicate-display-ID diagnostics, not register path/schema errors. The workflow's final diff check still reports a 12-line CSV delta (six data rows) against the committed CSV, while the Markdown output is byte-current. Therefore the structural/path-coverage gate is passed, but exact CSV regeneration parity is not yet complete; reconcile those six non-Markdown row differences before calling the generated CSV byte-for-byte current.
