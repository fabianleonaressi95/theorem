# Pellis — core bibliography and source-level audit

**Prepared:** 3 December 2026  
**Audience:** Stergios Pellis  
**Scope:** source selection for the Q6 / RGS / PRISM mathematical programme, repository bibliography, prior-chat references and the 2 December literature-discovery corpus.  
**Status:** critical bibliography and review plan. This is not a claim that every listed paper has received a full-PDF referee-level audit.

## Executive result

The material is best presented as a **25-source core**, with separate appendices for Pellis's own additional manuscripts, the eight papers discovered in the Facebook-group export, and exploratory/non-standard sources raised in earlier chats.

The defensible scientific route for the current mathematical work is:

1. Discrete Cartan/Riemann–Cartan geometry: coframes, independent connection variables, torsion, curvature, holonomy and Bianchi identities.
2. Compatible discretization: cochain complexes, Hodge Laplacians, FEEC and convergence.
3. Lattice gauge theory: edge parallel transports, plaquette holonomy, gauge covariance and physical Hilbert-space factorization.
4. Spin and spectral geometry: Dirac operators on spherical space forms, including the Poincaré quotient.
5. Pellis comparison: reconstruct the author's GSR/operator claims with exact normalizations and free parameters.
6. Induced gravity/SUSY: only after specifying the graded operator, field content, regulator and heat-kernel coefficients.

No source below proves the complete Q6 → Lorentzian 4D → PSU/RGS construction. The references supply methods, comparison theorems and independent constraints.

### Epistemic labels

- **A — core primary/reference:** indispensable for a precise mathematical question.
- **B — comparison:** directly relevant but with different geometry, dimension or hypotheses.
- **C — author proposal/preprint:** source to reconstruct and test, not a consensus result.
- **D — exploratory/non-standard:** preserve provenance; do not use as a premise.
- **Metadata checked:** title/authors/venue/DOI or arXiv record confirmed.
- **Abstract checked:** source identity and abstract inspected; full argument not audited.
- **Full text audited:** use only after a page-by-page proof/derivation audit. This document does not assign that label merely because an abstract or publisher page was read.

## 1. The 25-source core bibliography

### I. Discrete Cartan geometry, torsion and curvature

**1. Christiansen, S. H.; Hu, K.; Lin, T. (2026).** “Extended Regge Complex for Linearized Riemann-Cartan Geometry and Cohomology.” *Foundations of Computational Mathematics*. DOI: https://doi.org/10.1007/s10208-026-09746-w.  
**Priority A. Metadata and publisher article page checked.** The paper constructs a discrete extension of the Regge complex for linearized Riemann–Cartan geometry on triangulations and proves a cohomology theorem. Its twisted complex encodes coframes and connection 1-forms, with torsion and curvature at the next degree. This is the closest direct mathematical comparator for the Q6 Cartan programme. **Transfer limit:** it is a linearized simplicial construction in three dimensions; it does not supply nonlinear SL(2,C) link variables on cubical Q6 or the desired Lorentzian refinement theorem.

**2. Schmidt, J.; Kohler, C. (2001).** “Torsion Degrees of Freedom in the Regge Calculus as Dislocations on the Simplicial Lattice.” *General Relativity and Gravitation* 33, 1799–1807. DOI: https://doi.org/10.1023/A:1013031402382.  
**Priority B. Metadata and abstract checked.** Introduces dislocations in addition to disclinations and gives a discrete Einstein–Cartan action with stationarity equations. **Transfer limit:** simplicial conical defects are not identical to the current Q6 link/coframe construction.

**3. Hamber, H. W.; Kagel, G. (2004).** “Exact Bianchi identity in Regge gravity.” *Classical and Quantum Gravity* 21, 5915–5948. DOI: https://doi.org/10.1088/0264-9381/21/24/013; arXiv:gr-qc/0107031.  
**Priority A/B. Metadata and abstract checked.** Derives an exact discrete Bianchi identity from ordered products of rotation matrices around null-homotopic paths, not merely a weak-curvature linearization. **Q6 use:** benchmark for deriving and testing the ordered boundary-product identity on each elementary 3-cell. **Transfer limit:** Regge deficit rotations and an independent non-Abelian SL(2,C) connection must not be conflated.

**4. Regge, T. (1961).** “General relativity without coordinates.” *Il Nuovo Cimento* 19, 558–571. DOI: https://doi.org/10.1007/BF02733251.  
**Priority A/B. Metadata checked.** Foundational simplicial metric curvature via deficit angles. **Use:** comparison baseline for metric/discrete curvature. **Transfer limit:** it does not define independent Cartan connection variables or prove torsion dynamics.

### II. Hodge theory, incidence complexes and FEEC

**5. Arnold, D. N.; Falk, R. S.; Winther, R. (2006).** “Finite element exterior calculus, homological techniques, and applications.” *Acta Numerica* 15, 1–155. DOI: https://doi.org/10.1017/S0962492906210018.  
**Priority A. Metadata and abstract checked.** FEEC uses differential-form subcomplexes and commuting projections to preserve structure in discretization of Hodge, Maxwell, elasticity and eigenvalue problems. **Q6 use:** model for proving that discrete differentials commute with projections and for separating finite identities from continuum stability/convergence. **Transfer limit:** FEEC does not automatically prove convergence for the chosen Q6 refinement family; mesh, spaces, projections and estimates must be supplied.

**6. Arnold, D. N.; Falk, R. S.; Winther, R. (2010).** “Finite element exterior calculus: from Hodge theory to numerical stability.” *Bulletin of the American Mathematical Society* 47, 281–354. DOI: https://doi.org/10.1090/S0273-0979-10-01278-4.  
**Priority A.** Structural overview and stability theory complementing source 5. **Use:** state precisely which FEEC hypotheses (bounded cochain projections, subcomplex, Poincaré estimates, approximation properties) are actually available.

**7. Dodziuk, J. (1976).** “Finite-difference approach to the Hodge theory of harmonic forms.” *American Journal of Mathematics* 98(1), 79–104. DOI: https://doi.org/10.2307/2373615.  
**Priority A/B. Metadata checked.** Early discrete approximation of Hodge theory. **Use:** mathematical comparator for discrete harmonic forms. **Transfer limit:** a citation does not supply Mosco convergence or spectral convergence for the particular Q6 family.

**8. Lim, L.-H. (2020).** “Hodge Laplacians on Graphs.” *SIAM Review* 62(3), 685–715. DOI: https://doi.org/10.1137/18M1223101.  
**Priority A. Metadata and abstract checked.** Explains graph Hodge Laplacians, cohomology and the linear-algebraic structure AB=0. **Use:** finite incidence/Hodge identities and graph-level sanity checks. **Transfer limit:** graph Hodge theory is not the full cubical cochain complex, nor a continuum Cartan theory.

**9. Horak, D.; Jost, J. (2013).** “Spectra of combinatorial Laplace operators on simplicial complexes.” *Advances in Mathematics* 244, 303–336. DOI: https://doi.org/10.1016/j.aim.2013.04.012.  
**Priority B.** Higher-dimensional combinatorial Laplacians and spectral comparison. **Use:** distinguish graph Laplacian spectra from higher cochain Laplacians and their multiplicities.

### III. Lattice gauge fields, links and entanglement

**10. Kogut, J. B. (1979).** “An Introduction to Lattice Gauge Theory and Spin Systems.” *Reviews of Modern Physics* 51, 659–713. DOI: https://doi.org/10.1103/RevModPhys.51.659.  
**Priority A. Metadata and abstract checked.** Standard review of lattice gauge variables, loop observables, transfer matrices, criticality and continuum-limit questions. **Q6 use:** edge parallel transport, gauge invariance and Wilson-loop/plaquette conventions. **Transfer limit:** a finite Q6 calculation is not itself a continuum gauge theory.

**11. Hategan-Marandiuc, M. (2024).** “Entanglement entropy in lattices with non-Abelian gauge groups.” *Physical Review D* 109, 094501. DOI: https://doi.org/10.1103/PhysRevD.109.094501; arXiv:2404.05851.  
**Priority A/B. Metadata and abstract checked.** Shows that the physical Hilbert space in non-Abelian lattice gauge theories need not have the same local factorization property as in Abelian cases; matter fields change the conclusion. **Q6 use:** essential constraint before defining subsystem entropy or applying tensor-factor entanglement formulae to a gauge-constrained state space.

### IV. Spin geometry and Poincaré spherical space forms

**12. Bär, C. (1996).** “The Dirac Operator on Space Forms of Positive Curvature.” *Journal of the Mathematical Society of Japan* 48(1), 69–83. DOI: https://doi.org/10.2969/jmsj/04810069.  
**Priority A/B. Metadata and abstract checked.** Calculates Dirac spectra on spherical space forms and characterizes manifolds with many Killing spinors. **Use:** compare the exact spinorial spectrum of S³/2I with the repository's scalar spectrum and representation conventions. **Transfer limit:** it does not identify a finite Q6 Dirac operator with the continuum quotient operator.

**13. Ikeda, A. (1995).** “On the Spectrum of Homogeneous Spherical Space Forms.” *Kodai Mathematical Journal* 18, 57–67. DOI: https://doi.org/10.2996/kmj/1138043353.  
**Priority A/B. Metadata and primary PDF checked.** Gives explicit spectra for homogeneous spherical space forms through their generating functions. Particularly relevant to the scalar spectrum comparison for the Poincaré quotient. The 1980 companion foundation is “On the spectrum of a Riemannian manifold of positive constant curvature,” *Osaka Journal of Mathematics* 17(1), 75–93, DOI: https://doi.org/10.18910/5171. **Use:** source-level check of quotient multiplicities and generating functions; do not infer observed cosmic topology from the spectral calculation.

**14. Witt, F. (2008).** “Special metrics and Triality.” *Advances in Mathematics* 219, 1972–2005. DOI: https://doi.org/10.1016/j.aim.2008.07.017; arXiv:math/0602414.  
**Priority B.** Relevant to special structures, triality and spinorial geometry. **Use:** representation/structure comparison only; not a derivation of the physical PSU interpretation.

**15. Bourguignon, J.-P.; Hijazi, O.; Milhorat, J.; Moroianu, A.; et al. (2015).** *A Spinorial Approach to Riemannian and Conformal Geometry*. EMS, DOI: https://doi.org/10.4171/136.  
**Priority A/B.** Monograph for Dirac operators, spin geometry and conformal methods. **Use:** fix spin structures, conventions and analytic hypotheses before spectral comparison.

### V. Emergent geometry and entanglement

**16. Van Raamsdonk, M. (2010).** “Building up spacetime with quantum entanglement.” arXiv:1005.3035; DOI: https://doi.org/10.1142/S0218271810018529.  
**Priority B.** Conceptual holographic argument relating entanglement and spacetime connectivity. **Transfer limit:** not a proof that a Q6 graph or two-sheet involution generates a metric.

**17. Ryu, S.; Takayanagi, T. (2006).** “Holographic Derivation of Entanglement Entropy from AdS/CFT.” *Physical Review Letters* 96, 181602. DOI: https://doi.org/10.1103/PhysRevLett.96.181602; arXiv:hep-th/0603001.  
**Priority A/B.** RT formula in its holographic setting. **Use:** comparison for any proposed area/entropy relation. **Transfer limit:** requires holographic assumptions and a well-defined entropy; it cannot be imported from graph surface area alone.

**18. Swingle, B. (2012).** “Entanglement renormalization and holography.” *Physical Review D* 86, 065007. DOI: https://doi.org/10.1103/PhysRevD.86.065007.  
**Priority B.** MERA/holographic analogy. **Use:** comparison for multiscale graph organization, not proof of emergent spacetime.

**19. Faulkner, T.; Lewkowycz, A.; Maldacena, J. (2013).** “Quantum corrections to holographic entanglement entropy.” arXiv:1307.2892.  
**Priority B.** Quantum correction to RT in a specified holographic setting. **Use:** comparison only after defining Q6 Hilbert space, state and entropy.

### VI. Sakharov induced gravity, heat kernel and SUSY

**20. Sakharov, A. D. (1967).** “Vacuum quantum fluctuations in curved space and the theory of gravitation.” *Doklady Akademii Nauk SSSR* 177(1), 70–71. English translation: *Soviet Physics Doklady* 12, 1040–1041 (1968). A separate 1991 republication/translation is *Physics-Uspekhi* 34(5), 394; DOI: https://doi.org/10.1070/PU1991v034n05ABEH002498. Original 1967 record: https://www.mathnet.ru/eng/dan33444.  
**Priority A/B. Original and translation metadata checked.** Foundational induced-gravity proposal: curvature-dependent gravitational action is interpreted as a contribution from quantum vacuum fluctuations. **Use:** historical starting point for the induced Einstein–Hilbert term. **Transfer limit:** Sakharov's proposal does not specify the Q6 field content, regulator, graded trace or coefficient.

**21. DeWitt, B. S. (1965).** *Dynamical Theory of Groups and Fields*. Gordon and Breach.  
**Priority B.** Foundational background for covariant field theory and effective-action methods. **Use:** formal reference; exact page/equation locators required before quoting formulas.

**22. Witten, E. (1982).** “Constraints on supersymmetry breaking.” *Nuclear Physics B* 202, 253–316. DOI: https://doi.org/10.1016/0550-3213(82)90071-2.  
**Priority B. Metadata checked.** Standard supersymmetry-breaking analysis. **Use:** only if a genuine supersymmetry algebra and field content have been defined. **Transfer limit:** it does not make an arbitrary boson/fermion pairing in a finite graph a supersymmetric model.

**23. Gilkey, P. B.** *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem*. CRC Press.  
**Priority A/B; edition and precise page locators to be fixed in the final citation.** Standard source for heat-kernel coefficients and local invariants. **Use:** coefficient calculation for the actual Laplace-type operator and bundle, with dimension and sign conventions fixed.

**Supertrace rule:** the graded heat trace Str(exp(-tD²)), the ordinary effective-action trace Tr log D, and a superdeterminant are different objects. A SUSY cancellation in a supertrace does not automatically produce a nonzero Einstein–Hilbert term. For an induced-gravity claim specify the graded bundle, bosonic/fermionic operator blocks, statistics signs, gauge-fixing ghosts, boundary conditions, regulator, Seeley–DeWitt coefficient and renormalization prescription. This remains an open calculation for Q6/RGS.

### VII. Pellis source anchor

**24. Pellis, S. (2025).** “Fine-Structure Constant via the Golden Spheres Resonance.” Written 11 September 2025; posted on SSRN 2 October 2025; 52 pages. DOI: https://doi.org/10.2139/ssrn.5473588.  
**Priority C — author's manuscript/preprint. Metadata and SSRN abstract checked.** The abstract describes φ-scaled nested spheres, discrete standing-wave modes, the Pellis Function and an approximation to the inverse fine-structure constant. The SSRN record showed zero references when checked. **Review target:** reproduce modal frequencies and weights, normalization, truncation/cutoff and numerical value; identify which quantities are derived and which are selected. Do not present a close numerical match as a derivation of α.

**25. Pellis, S. (2023).** “Unity Formulas for the Coupling Constants and the Dimensionless Physical Constants.” *Journal of High Energy Physics, Gravitation and Cosmology* 9(1) (2023). DOI: https://doi.org/10.4236/jhepgc.2023.91021.  
**Priority C — author's published article. Metadata and journal page checked.** The abstract presents proposed relations among dimensionless constants and coupling constants. **Review target:** dimensional consistency, independent inputs, selected/fitted coefficients, uncertainty propagation and out-of-sample predictions. Publication in a journal does not substitute for independent replication.

## 2. Pellis corpus — additional papers to review

These records were explicitly cited in prior conversations or already present in the Pellis dossier. They belong in the author's corpus inventory; metadata/version status must be checked paper by paper before final citation:

- “Dimensionless Unification of the Fundamental Interactions” (SSRN 4201780, 2022).
- “Dimensionless Solution for the Cosmological Constant” (SSRN 4219292, 2022; revised 19 December 2022).
- “Theoretical Value of the Gravitational Constant” (SSRN 4442074, 2023).
- “Poincaré Dodecahedral Space Solution of The Shape of The Universe” (SSRN 4316617; posted 5 January 2023, revised 17 April 2023). Its abstract proposes a Poincaré dodecahedral universe and density parameters; it is an author manuscript, not an accepted observational determination.
- “Unification of the Microcosm and the Macrocosm” (SSRN 4429653, posted 13 May 2023).
- “Dimensionless Theory of Everything” (SSRN 4469668, posted 5 June 2023).
- “Euler's identity in unification of the fundamental interactions” (SSRN 4702100, posted 13 February 2024).
- A. K. Golmankhaneh, S. Pellis, M. Zingales, “Fractal Schrödinger equation: implications for fractal sets,” *Journal of Physics A: Mathematical and Theoretical* 57 (2024), 185201. Publisher record and exact metadata should be rechecked before final use.
- Other GSR/Golden Function manuscripts listed in the author's source bibliographies (Golden Function Model of the Origin of α, Parthenon, seismic scaling, DNA geometry, unified particle equation, temporal quantization, black-hole entropy, quantum entanglement, fluid dynamics). Treat each SSRN/ResearchGate item as a separate versioned record; do not count mirrors as independent papers.

### Mandatory Pellis paper-review template

For each item extract: exact claim and equation; definitions, dimensions, units and conventions; independent inputs; free/fitted/modal coefficients and justification; normalization, cutoff and sensitivity; derivation versus numerical coincidence/fit; comparison with accepted value and uncertainty; independent reproduction; falsifiable prediction and decision rule; and what the paper does not establish.

## 3. Eight-paper shortlist from the 2 December Entanglement & Emergence scrape

The first-screen document records 705 posts, 638 with text, 431 distinct arXiv URL candidates and 29 DOI-shaped strings in 21 posts. These are counts of a social-media export, not 431 verified unique papers or 29 valid DOI records. The eight-paper dossier explicitly states that it is abstract/available-record-level, not a full-PDF referee review.

| # | Paper / arXiv | Why useful | Exact limit for THEOREM |
|---|---|---|---|
| 1 | Salvatore D. Pace, Sakura Schäfer-Nameki, Carolyn Zhang, “The SymTFT and Quantum Phases of Matter”, arXiv:2611.21715 | Taxonomy of ordinary/generalized/fusion-category symmetry, defects and anomalies | A two-sheet involution alone is not fusion-category or SymTFT data |
| 2 | Naveen Balaji Umasankar, “Twist and Shout: defect lines on the Rényi torus”, arXiv:2611.25032 | Defect-line and Rényi observable in 2D CFT | Requires a specified CFT, state, replica construction and defect data |
| 3 | Chen Yang, Yu-An Chen, “Higher-Group Statistics on Lattices”, arXiv:2611.16962 (12 Nov 2026) | Berry phases of closed hopping sequences and local moves | A Q6 holonomy is not automatically higher-group statistics |
| 4 | Meng Sun, Zongyuan Wang, Bowen Yang, Nathanan Tantivasadakarn, Yu-An Chen, “Non-Clifford quantum cellular automata from invertible topological quantum field theories”, arXiv:2607.21697 (23 Jul 2026; v2 30 Oct 2026) | QCA construction from TQFT data | A QCA must be a locality-preserving automorphism of the local operator algebra |
| 5 | Zong-Yue Hou, Yuzhen Zhang, Zhi-Cheng Yang, Yingfei Gu, “Spinal reflected entropy reveals logical magic”, arXiv:2611.31375 (23 Nov 2026) | State-dependent entanglement observable in topological stabilizer codes | Must define Q6 Hilbert space, subsystem algebra, state and entropy |
| 6 | Zhiyao Lu, Shu-Heng Shao, “On reflection positivity of lattice chiral fermions”, arXiv:2611.20084 (15 Nov 2026) | Reflection positivity and chiral lattice fermions | Cannot assume OS positivity or a continuum chiral limit for Q6 |
| 7 | Dazhuo Cheng, Hexuan Li, Gong Cheng, Ling-Yan Hung, “Discretising 2D Fermionic CFTs”, arXiv:2611.11807 (9 Nov 2026) | Discrete fermionic CFTs and spin structures | 2D non-chiral setting; not a 4D Lorentzian limit |
| 8 | Mohamed M. Anber, “Center anomalies without twists: torsion, exact degeneracies, and condensates”, arXiv:2611.21743 (16 Nov 2026) | Center anomalies, torsion and exact degeneracy in a Hamiltonian setting | Identify actual cohomology, symmetry action and operator algebra before transfer |

**Metadata update (3 December):** all eight titles, author lists and arXiv v1 identifiers/dates have now been checked against arXiv records. The Non-Clifford QCA record has a v2 dated 30 October 2026. The SymTFT review is submitted to the *Annual Review of Condensed Matter Physics*. These remain preprints/review submissions unless a version-of-record is independently confirmed. **Full-text status:** the eight PDFs have not yet each received a page-by-page proof audit; the dossier remains abstract/record-level. Next step is to download each primary PDF and write an individual source sheet with theorem/equation/page locators.

The other arXiv IDs in the research map (including 2605.28942, 2603.12313v2, 2606.19873 and 2607.02280) remain a second-tier discovery queue, not part of the 25-source core.

## 4. Prior-chat bibliography recovery — separate exploratory annex

### A. Harari–Shupe rishon model

- H. Harari (1979), “A Schematic Model of Quarks and Leptons,” *Physics Letters B* 86, 83–86. DOI: https://doi.org/10.1016/0370-2693(79)90626-9.
- M. A. Shupe (1979), “A Composite Model of Leptons and Quarks,” *Physics Letters B* 86, 87–92. DOI: https://doi.org/10.1016/0370-2693(79)90627-0.
- H. Harari, N. Seiberg (1982), “The Rishon Model,” *Nuclear Physics B* 204, 141–167. DOI: https://doi.org/10.1016/0550-3213(82)90426-6.
- A. Elbaz (1986), geometrical rishon-model paper, *Physical Review D* 34, 1612. DOI: https://doi.org/10.1103/PhysRevD.34.1612.

These are historical composite-model proposals. They do not show that eight bagua trigram states are rishons or that the Standard Model follows from Q6. That would require explicit gauge representations, charge assignments, anomaly cancellation and phenomenological constraints.

### B. Manuel Alfaro — Medium / Fundamental Density Theory

The exact article corrected by the user is:

Manuel Alfaro, “Open-Sourcing the Universe’s Code: Rebuilding Loop Quantum Gravity from First Principles,” Medium, 14 September 2025:  
https://medium.com/@m.alfaro.007/open-sourcing-the-universes-code-rebuilding-loop-quantum-gravity-from-first-principles-727ea83f7b0d

The essay claims to reconstruct LQG from a maximum inward-pressure bound Fmax=c⁴/(4G), helical worldlines, linking numbers and density/pressure interpretations. It is a Medium author essay, not a peer-reviewed LQG source. Audit it against LQG definitions of holonomy, flux, spin networks, area/volume operators and Hamiltonian constraints. A topological analogy between linking numbers and spin labels is not a representation-theoretic derivation.

Additional Medium installments include:
- “The Universe as a 3-Sphere” (13 March 2026): https://medium.com/@m.alfaro.007/open-sourcing-the-universes-code-the-universe-as-a-3-sphere-9427fafa8c75
- “Consensus Reality is Entanglement” (8 May 2026): https://medium.com/@m.alfaro.007/open-sourcing-the-universes-code-consensus-reality-is-entanglement-f43b3b65224d
- “The Millennium Problems Were Density Problems All Along” (9 June 2026): https://medium.com/@m.alfaro.007/open-sourcing-the-universes-code-the-millennium-problems-were-density-problems-all-along-73bfd9106f80

These are author-posted FDT claims and must be assessed against primary mathematical papers and independent proofs. Do not conflate **Manuel Alfaro** with the separate unresolved **Manuel Álvaro / parastatistics** reference mentioned in chat.

### C. Manuel Álvaro and parastatistics

**Unresolved.** Exact author identity, article title, venue and URL were not recovered. Do not invent a paper or assume this is Manuel Alfaro. Search the exact earlier chat link or ask the user only if the original reference cannot be recovered.

### D. Massimo Corbucci

Prior-chat titles to preserve as source leads:
- *La Nuova Tavola Periodica dei 112 Elementi Chimici*;
- *L’Ordine di Riempimento dei Livelli Atomici* (1998);
- *La Disposizione Barionica* (1999);
- “La vera scoperta di Rutherford sul nucleo,” *I Nuovi Enigmi della Scienza* 2 (Dec 2022–Jan 2023);
- “L’origine della materia” (Anima.TV, 2010);
- *La fisica estrema* (2016);
- *Il mistero dello spazio, del tempo e… della gravità* (2016);
- *La fisica dell’intenzione* (2010);
- *Alla scoperta della particella di Dio* (2009–2012).

**Status:** primary copies, stable URLs, publisher and page metadata still to be retrieved. Keep this as an author-claims dossier, not standard nuclear/particle-physics references. Compare claims with measured nuclear masses, shell structure, baryon spectroscopy and established quantum numbers.

### E. Haramein / PSU and related proposals

Prior chats cited Nassim Haramein, *The Schwarzschild Proton*, *The Connected Universe* and the Haramein–Rauscher metric. **Status:** exact primary versions, publication status and stable records still require a dedicated audit. Treat as non-standard hypotheses; do not cite as established GR or quantum gravity.

### F. Ighina, De Aquino, Mosca and Leedskalnin

- Pier Luigi Ighina, “Legge del Ritmo” material: https://fortunadrago.wordpress.com/approfondimenti/pier-luigi-ighina/legge-del-ritmo. This is a compilation page; separate attributed excerpts from editorial commentary.
- Fran De Aquino, *Gravitational Energy Control* (February 2026 Library PDF): author collection; claims require dimensional, mathematical and experimental audit.
- Fabio Mosca, “L’Etere verticale rivelato”: publication metadata and primary copy unresolved.
- Edward Leedskalnin, *Magnetic Current*: recover primary edition before attributing claims.

These sources are retained for history-of-ideas comparison, not as premises for Q6 Cartan, gravity or electromagnetism.

## 5. Corrected source-status findings

1. **Christiansen–Hu–Lin (2026)** is an important new comparator: it proves cohomology for a linearized Riemann–Cartan Regge complex. It strengthens the mathematical literature map, but does not close the nonlinear cubical Q6 problem.
2. **Sakharov's original citation** is *Doklady Akademii Nauk SSSR* 177(1), 70–71 (1967). The English 1968 translation is *Soviet Physics Doklady* 12, 1040–1041; a separate 1991 *Physics-Uspekhi* translation/republication has DOI 10.1070/PU1991v034n05ABEH002498. Do not assign the 1991 DOI to the 1967 original.
3. **Hategan-Marandiuc (2024)** directly warns that non-Abelian gauge-invariant physical Hilbert spaces may fail local factorization. Consider this before any Q6 gauge-entanglement claim.
4. **Pellis GSR (SSRN 5473588)** is a 52-page SSRN manuscript posted 2 October 2025, written 11 September 2025. The abstract describes a proposed framework; the SSRN record showed zero references when checked. Review as an author's manuscript, not independently validated work.
5. **Pellis Poincaré dodecahedral-space manuscript (SSRN 4316617)** was posted 5 January 2023 and revised 17 April 2023; its abstract proposes the Poincaré space form and cosmological density parameters. The exact mathematical spectrum of S³/2I in THEOREM is a separate representation-theoretic result; it does not prove that the observed universe has that topology.
6. **Facebook scrape counts** are discovery metadata only. 431 arXiv URL candidates are not 431 unique validated papers; 29 DOI-shaped strings are not 29 validated DOI records.

## 6. Work plan to reach a genuine referee-level review

### Phase 1 — metadata and identity
Resolve every DOI against Crossref/publisher and every arXiv ID against arXiv; store canonical title, full author list, version, submission/revision dates, journal, DOI, license and stable URL. Deduplicate versions and mirrors. Flag corrections, retractions and missing primary copies.

### Phase 2 — full-text extraction
For each core source and eight shortlisted arXiv papers, acquire the legal/open PDF; record theorem/equation/page numbers; transcribe definitions and hypotheses; reconstruct key derivations; distinguish theorem, conjecture, numerical evidence, interpretation and speculation; record code/data and reproduction status.

### Phase 3 — THEOREM crosswalk
Every row must name the exact repository theorem/audit, exact external result and hypotheses, map/operator/representation relating them, what transfers, what does not transfer, and a concrete test or proof obligation.

### Phase 4 — Pellis-facing package
Deliver a 3–5 page main bibliography and research-positioning note; source-by-source technical sheets for Pellis's papers; separate appendix for non-standard sources; and a reproducibility table with statuses METADATA_CHECKED, ABSTRACT_CHECKED, FULL_TEXT_REVIEWED, REPRODUCED or OPEN.

## 7. Immediate mathematical questions for the collaboration

1. Can the Christiansen–Hu–Lin linearized Riemann–Cartan complex be adapted to a cubical cell complex, and which cochain spaces and commuting maps are required?
2. Can Q6 link variables yield gauge-covariant face curvature and a 3-cell Bianchi identity without inserting Levi-Civita compatibility?
3. Can torsion be defined as covariant coframe closure and varied independently of the connection in a discrete action?
4. Which discrete Hodge/FEEC spaces support a genuine refinement and convergence theorem?
5. What spin structure and self-adjoint domain are required for a continuum Dirac operator on the Poincaré quotient?
6. Does the proposed Q6 graded operator have a genuine supercharge and a regulated heat-kernel supertrace? If so, which coefficient produces which induced gravitational term?
7. Can Pellis's modal weights be derived from an independent variational/dynamical principle rather than selected to reproduce a target constant?

**Conclusion:** this bibliography gives Pellis a disciplined map of mathematical tools, direct comparators, his own claims to reconstruct, and exploratory leads requiring primary-source recovery. It does not imply that RGS–PSU–PRISM has already been derived or physically validated.


## 8. Phase-II update (3 December 2026)

The follow-on source-level audit is now recorded in [14 — Full-text audit and THEOREM crosswalk](14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md). This addendum supersedes the earlier sentence in §3 that described the entire eight-paper shortlist as awaiting PDF retrieval.

- Full-text renderings reviewed: Pellis GSR (2025), Pellis *Unity Formulas* (2023, selected dependency chain), Pace–Schäfer-Nameki–Zhang SymTFT review, Umasankar Rényi defect-line paper, Sun et al. QCA (main construction and selected appendices), and Anber center-anomaly paper (main text and key sections).
- Partial text reviewed: Hou et al. spinal reflected entropy; Cheng et al. fermionic CFT.
- Abstract/metadata only: Yang–Chen higher-group statistics; Lu–Shao reflection positivity.
- No external calculation has yet been independently reproduced. Full-text inspection is not equivalent to a referee-level proof audit.
- A new exact conditional check was identified in GSR: if the stated spectrum is \(\varphi^{-n}\) and the modal state is normalized, the expectation is bounded above by 1. It cannot equal \(\alpha^{-1}\) without an independently fixed scale factor or a different operator spectrum. The precise equations should be checked against page images before sending a formal correction.
- The GSR manuscript's own variational section proposes adjustable inter-shell couplings and inverse design to reproduce target weights. These parameters must be fixed independently of \(\alpha\) for the model to make a prediction.
- The 2023 Unity Formulas chain explicitly invokes a micro-lattice cell-count postulate linking \(N_A\), the Bohr/hydrogen scale and \(l_{Pl}\). That premise is treated as an input until independently derived.



## 9. Executable audit update

The GSR and Unity Formula checks are now implemented in `audits/pellis_constant_audits.py`, tested in `tests/test_pellis_constant_audits.py`, and configured in GitHub Actions. See [the audit protocol](../../docs/PELLIS_CONSTANT_AUDITS.md) and [the full-text crosswalk, §11](14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md).

Important refinement: Pellis's Eq. (43) in the 2023 paper is an identity after substituting the standard definitions of the Planck length, electron gravitational coupling, and Bohr radius. The additional micro-lattice cell-count postulate is the substantive extra premise; Eq. (44) follows algebraically after that postulate. The numerical comparison with exact SI Avogadro constant is recorded in the executable report, with the limited uncertainty caveat stated there.
