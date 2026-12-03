# THEOREM — unified Pellis bibliography audit

**Date:** 3 December 2026
**Baseline:** `theorem` `origin/main` @ `f90cde93`; companion `rgs-qlg-quaternion-bridge` @ `7842c60`
**Purpose:** one consolidated, traceable bibliography for the Pellis dossier. This document **indexes and audits existing registers**; it does not re-verify every DOI against publishers. Where a source's verification status was recorded by a previous audit, that status is inherited and cited.

## Source registers consolidated

| Register | Path | Coverage |
|---|---|---|
| Consolidated bibliography review | `collaborations/pellis/12_CONSOLIDATED_BIBLIOGRAPHY_REVIEW.md` | Core 25 + Pellis corpus + exploratory annex |
| Core bibliography and source audit | `collaborations/pellis/13_CORE_BIBLIOGRAPHY_AND_SOURCE_AUDIT.md` | 25-source core with priority A–D and epistemic labels |
| Full-text audit and THEOREM crosswalk | `collaborations/pellis/14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md` | Source sheets for Pellis GSR/Unity + 8-paper shortlist |
| Executable constant audits | `audits/pellis_constant_audits.py`, `docs/PELLIS_CONSTANT_AUDITS.md` | GSR spectral bound; Unity Formula N_cells vs N_A |
| Ratti/FDT critical integration | `research/FDT_RATTI_BIBLIOGRAPHY_AND_CRITICAL_INTEGRATION.md` | Vacuum-extraction proposal + standard-physics references |
| Central bibliography tree | `bibliography/` (15 sector READMEs + `FORMULA_EXTRACTION_REGISTER.md`) | Spin glasses, Wyler–Hua, gauge/QFT, teleparallel, holography, FEEC/discrete geometry, special functions, critical/non-standard |
| Issue #402 seed list | GitHub issue #402 body | Vesica/Jitterbug/Cartan/teleparallel seeds |
| Issues #398–#401 seeds | GitHub issue bodies | Gray, Verheyen, Matsumoto–Segerman, Barrallo, Baldi, Kobayashi–Nomizu, Cartan 1928, Ehresmann 1950, Krššák et al. 2019, Fuller 1975, Universe 2021 |

## Status labels used

- **PROVENANCE VERIFIED** — the document/source chain is traced (file, commit, recovered hash); says nothing about correctness of content.
- **BIBLIOGRAPHICALLY VERIFIED** — title/authors/venue/DOI or stable URL confirmed against a catalogue record.
- **CONTENT VERIFIED** — full text obtained and argument/derivation inspected (not necessarily re-proved).
- **RELEVANCE CONFIRMED** — the source is confirmed to address the stated mathematical subject; transfer to our setting still requires work.
- **UNVERIFIED** — metadata incomplete, mirror-only, or claim not checked.

---

## 1. Pellis author corpus (priority C — author manuscripts)

| # | Reference | Metadata | Status | What it establishes | Our use justified? |
|---|---|---|---|---|---|
| P1 | S. Pellis, "Fine-Structure Constant via the Golden Spheres Resonance" (written 11 Sep 2025; SSRN 2 Oct 2025; 52 pp) | DOI 10.2139/ssrn.5473588; RG DOI 10.13140/RG.2.2.35410.00968 | **BIBLIOGRAPHICALLY VERIFIED + CONTENT VERIFIED** (full-text audit in doc 14 §2) | Proposed φ-scaled spherical modal construction and GSR expectation; **does not** derive modal weights independently | Yes — as object of audit, not as established physics. Executable check: `pellis_constant_audits.py` proves the expectation is a convex combination bounded by spectral max under declared `λ_n=φ^{−n}`; reaching `α^{−1}` requires an independent scale |
| P2 | S. Pellis, "Unity Formulas for the Coupling Constants and the Dimensionless Physical Constants", JHEPGC 9(1) (2023) | DOI 10.4236/jhepgc.2023.91021 | **BIBLIOGRAPHICALLY VERIFIED + CONTENT VERIFIED** (selected chain, doc 14 §3/§11) | Proposed dimensionless relations among coupling constants | Yes — audit object. Eq. (43) is an algebraic identity after definitions; the micro-lattice cell-count postulate `N_cells=a₀/(2e l_Pl)` is the substantive extra premise; `N_cells` vs exact `N_A` differ by `3.65e-05` relative (executable audit) |
| P3 | S. Pellis, "Dimensionless Unification of the Fundamental Interactions" (2022) | SSRN DOI 10.2139/ssrn.4201780 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending full-text audit |
| P4 | S. Pellis, "Dimensionless Solution for the Cosmological Constant" (2022; rev. 19 Dec 2022) | SSRN DOI 10.2139/ssrn.4219292 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending |
| P5 | S. Pellis, "Theoretical Value of the Gravitational Constant" (2023) | SSRN DOI 10.2139/ssrn.4442074 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending |
| P6 | S. Pellis, "Poincaré Dodecahedral Space Solution of The Shape of The Universe" (posted 5 Jan 2023; rev. 17 Apr 2023) | SSRN DOI 10.2139/ssrn.4316617 | BIBLIOGRAPHICALLY VERIFIED | Proposes Poincaré dodecahedral universe + density parameters | Relevance CONFIRMED to our S³/2I spectral work **only as motivation**; does not establish topology |
| P7 | S. Pellis, "Unification of the Microcosm and the Macrocosm" (2023) | SSRN DOI 10.2139/ssrn.4429653 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending |
| P8 | S. Pellis, "Dimensionless Theory of Everything" (2023) | SSRN DOI 10.2139/ssrn.4469668 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending |
| P9 | S. Pellis, "Euler's identity in unification of the fundamental interactions" (2024) | SSRN DOI 10.2139/ssrn.4702100 | BIBLIOGRAPHICALLY VERIFIED | Author proposal | Pending |
| P10 | A. K. Golmankhaneh, S. Pellis, M. Zingales, "Fractal Schrödinger equation: implications for fractal sets", J. Phys. A 57 (2024) 185201 | Publisher record needs recheck | **UNVERIFIED** (metadata flagged in register) | Fractal-set Schrödinger equation | Pending metadata fix before citation |
| P11 | Pellis GSR-related manuscripts (Golden Function Model of α, Parthenon, seismic scaling, DNA geometry, unified particle equation, temporal quantization, BH entropy, entanglement, fluid dynamics) | SSRN/RG items | **UNVERIFIED** — each a separate versioned record; mirrors ≠ independent papers | Various author claims | Do not count as independent until versioned audit |

## 2. Discrete Cartan / Regge / torsion comparators (priority A/B)

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| C1 | S. H. Christiansen, K. Hu, T. Lin, "Extended Regge Complex for Linearized Riemann-Cartan Geometry and Cohomology", FoCM (2026) | DOI 10.1007/s10208-026-09746-w | BIBLIOGRAPHICALLY VERIFIED (article page) | Cohomology theorem for linearized Riemann–Cartan complex on triangulations; coframes + connection 1-forms; torsion/curvature at next degree | **Closest comparator** for Q6 Cartan programme (issues #400, Q9 of audit). Limit: 3D, linearized, simplicial — not our nonlinear cubical SL(2,ℂ) links |
| C2 | J. Schmidt, C. Köhler, "Torsion Degrees of Freedom in the Regge Calculus as Dislocations", GRG 33 (2001) 1799–1807 | DOI 10.1023/A:1013031402382 | BIBLIOGRAPHICALLY VERIFIED | Discrete Einstein–Cartan action with dislocations | Comparison baseline for torsion DOF |
| C3 | H. W. Hamber, G. Kagel, "Exact Bianchi identity in Regge gravity", CQG 21 (2004) 5915–5948 | DOI 10.1088/0264-9381/21/24/013; arXiv:gr-qc/0107031 | BIBLIOGRAPHICALLY VERIFIED | Exact discrete Bianchi identity from ordered plaquette products | Benchmark for ordered 3-cell boundary products on Q6's 160 cells |
| C4 | T. Regge, "General relativity without coordinates", Nuovo Cimento 19 (1961) 558–571 | DOI 10.1007/BF02733251 | BIBLIOGRAPHICALLY VERIFIED | Simplicial deficit-angle curvature | Baseline only; no independent connection variables |
| C5 | A. Golovnev, "The geometrical meaning of the Weitzenböck connection" | arXiv:2302.13599 (2023) | BIBLIOGRAPHICALLY VERIFIED | Teleparallel torsion geometry | Comparison for T^A=dE^A in Weitzenböck gauge (issue #400) |
| C6 | É. Cartan, *Leçons sur la géométrie des espaces de Riemann* (1928) | Book; no DOI | BIBLIOGRAPHICALLY VERIFIED | Cartan structure equations `T=dE+ω∧E`, `R=dω+ω∧ω` | Foundational conventions for #399/#400 |
| C7 | S. Kobayashi, K. Nomizu, *Foundations of Differential Geometry* Vol. I, Wiley (1963) | Book | BIBLIOGRAPHICALLY VERIFIED | Connections, curvature, Ehresmann theory | Reference for #399/#400 |
| C8 | A. Ehresmann, "Les connexions infinitésimales dans un espace fibré différentiable", Colloque de topologie Bruxelles (1950) 29–55 | Collected volume | **UNVERIFIED** (no DOI; classic) | Infinitesimal connections in fibre bundles | Primary source for `A_a^m` transformation law (#399) |
| C9 | M. Krššák et al., "Teleparallel theories of gravity: illuminating a fully invariant approach", CQG 36 (2019) 183001 | DOI 10.1088/1361-6382/ab2e1f | BIBLIOGRAPHICALLY VERIFIED | Teleparallel gravity review | Context for torsion-based actions (#400) |
| C10 | "Variational Principles in Teleparallel Gravity Theories", *Universe* 7 (2021) 114 | https://www.mdpi.com/2218-1997/7/5/114 | BIBLIOGRAPHICALLY VERIFIED | Variational teleparallel actions | Comparator for `T·B_⊥` candidates |

## 3. Hodge theory, incidence complexes, FEEC

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| H1 | D. N. Arnold, R. S. Falk, R. Winther, "Finite element exterior calculus…", Acta Numerica 15 (2006) 1–155 | DOI 10.1017/S0962492906210018 | BIBLIOGRAPHICALLY VERIFIED | FEEC framework: subcomplexes, commuting projections | Q6 FEEC layer (`rgs_q6_link_cartan_feec.py` q4_* functions; doc 13 §I.5) |
| H2 | Arnold, Falk, Winther, "…from Hodge theory to numerical stability", Bull. AMS 47 (2010) 281–354 | DOI 10.1090/S0273-0979-10-01278-4 | BIBLIOGRAPHICALLY VERIFIED | Stability theory complement | Same |
| H3 | J. Dodziuk, "Finite-difference approach to the Hodge theory of harmonic forms", AJM 98 (1976) 79–104 | DOI 10.2307/2373615 | BIBLIOGRAPHICALLY VERIFIED | Early discrete Hodge approximation | Comparator; does not supply Mosco/spectral convergence for Q6 |
| H4 | L.-H. Lim, "Hodge Laplacians on Graphs", SIAM Review 62 (2020) 685–715 | DOI 10.1137/18M1223101 | BIBLIOGRAPHICALLY VERIFIED | Graph Hodge Laplacians, `AB=0` structure | Finite incidence/Hodge identities |
| H5 | D. Horak, J. Jost, "Spectra of combinatorial Laplace operators on simplicial complexes", Adv. Math. 244 (2013) 303–336 | DOI 10.1016/j.aim.2013.04.012 | BIBLIOGRAPHICALLY VERIFIED | Higher combinatorial Laplacians | Distinguish graph vs cochain spectra |
| H6 | J. Jost et al. FEEC/DEC literature in `bibliography/discrete-geometry-combinatorics/` and `bibliography/morphodynamics-quantum/` | Sector READMEs | PROVENANCE VERIFIED (catalogued); per-item metadata varies | Discrete exterior calculus, varying graphs | Supports #636 monitoring suites and refinement questions |

## 4. Lattice gauge theory and non-Abelian links

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| G1 | J. B. Kogut, "An Introduction to Lattice Gauge Theory and Spin Systems", Rev. Mod. Phys. 51 (1979) 659–713 | DOI 10.1103/RevModPhys.51.659 | BIBLIOGRAPHICALLY VERIFIED | Lattice gauge variables, plaquette observables, transfer matrices | Link/holonomy conventions for Q6 SL(2,ℂ) links |
| G2 | M. Hategan-Marandiuc, "Entanglement entropy in lattices with non-Abelian gauge groups", PRD 109 (2024) 094501 | DOI 10.1103/PhysRevD.109.094501; arXiv:2404.05851 | BIBLIOGRAPHICALLY VERIFIED | Non-Abelian gauge-invariant Hilbert spaces may fail local factorization | Constraint before any Q6 gauge-entanglement claim |
| G3 | W. Rudin, *Fourier Analysis on Groups*, Wiley (1962) | Book | BIBLIOGRAPHICALLY VERIFIED | Harmonic analysis on finite groups | Molien/character computations (#669) |

## 5. Spin geometry, spherical space forms, spectral data

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| S1 | C. Bär, "The Dirac Operator on Space Forms of Positive Curvature", J. Math. Soc. Japan 48 (1996) 69–83 | DOI 10.2969/jmsj/04810069 | BIBLIOGRAPHICALLY VERIFIED | Dirac spectra on spherical space forms | Compare S³/2I spinor spectrum vs repository scalar spectrum |
| S2 | A. Ikeda, "On the Spectrum of Homogeneous Spherical Space Forms", Kodai Math. J. 18 (1995) 57–67 | DOI 10.2996/kmj/1138043353 | BIBLIOGRAPHICALLY VERIFIED (+ primary PDF checked per register) | Explicit homogeneous spherical space-form spectra | Source-level check of Poincaré-quotient multiplicities (T021–T046, `collaborations/pellis/01`) |
| S3 | A. Ikeda, "On the spectrum of a Riemannian manifold of positive constant curvature", Osaka J. Math. 17 (1980) 75–93 | DOI 10.18910/5171 | BIBLIOGRAPHICALLY VERIFIED | Companion foundation | Same |
| S4 | Bourguignon, Hijazi, Milhorat, Moroianu et al., *A Spinorial Approach to Riemannian and Conformal Geometry*, EMS (2015) | DOI 10.4171/136 | BIBLIOGRAPHICALLY VERIFIED | Dirac/spin geometry monograph | Fix spin-structure conventions before spectral comparison |
| S5 | F. Witt, "Special metrics and Triality", Adv. Math. 219 (2008) 1972–2005 | DOI 10.1016/j.aim.2008.07.017; arXiv:math/0602414 | BIBLIOGRAPHICALLY VERIFIED | Triality/special spin structures | Representation comparison only |
| S6 | S013 theorem record chain: Ikeda (1995), Lehoucq–Uzan–Weeks (2003), Aurich–Lustig–Steiner (2005), Aurich–Lustig (2012), Allcock (2018), Martin–Merino–Poddar–Roby (2026 preprint) | `theorems/S013-…md`; `bibliography/spin-geometry-quaternionic/spherical-space-forms/` | PROVENANCE VERIFIED; per-item status in S013 | Spherical space forms, Molien theory, diagonal SU(2) actions | Direct support for 2I/600-cell spectral work (#669) |
| S7 | Kitaoka Rumin formula audit materials | `bibliography/spin-geometry-quaternionic/KITAOKA_RUMIN_FORMULA_AUDIT.md` + scripts | PROVENANCE VERIFIED | Rumin complex on spherical space forms | T022/T023 audits |

## 6. Quaternionic / binary icosahedral / special functions

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| Q1 | L. K. Hua, *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*, AMS (1963) | DOI 10.1090/mmono/006 | BIBLIOGRAPHICALLY VERIFIED | Hua domains / Bergman-type kernels | Context for #84 Wilson fibre → Bergman/Hua limit question |
| Q2 | Wyler–Robertson–Gilmore–Adler chain (Wyler 1969/1971 C.R. notes; Robertson PRL 27 (1971) 1545; Gilmore PRL 28 (1972) 462; Adler FERMILAB-PUB-72/059-T) | DOIs on PRL items; C.R. notes no DOI | BIBLIOGRAPHICALLY VERIFIED | Historical α-from-geometry attempts, incl. critical assessment | **Critical historical audit only** — not a derivation path (`bibliography/wyler-hua/`) |
| Q3 | F. Dyson, "The Threefold Way…", J. Math. Phys. 3 (1962) 1199 | — | BIBLIOGRAPHICALLY VERIFIED | Symmetry classes of Hamiltonians | 2I representation context |
| Q4 | S. Cherkis, A. Kapustin, "Hyper-Kähler metrics from periodic monopoles", PRD 65 (2002) 084015 | DOI 10.1103/PhysRevD.65.084015 | BIBLIOGRAPHICALLY VERIFIED | Hyperkähler geometry | Quaternionic structure context |
| Q5 | DLMF chapters 5, 23, 24, 25, §2.10 | https://dlmf.nist.gov/ | CONTENT VERIFIED (NIST primary) | Special functions, modular forms, zeta | T083–T085 supergolden/Weber/Hurwitz audits |
| Q6 | G. Veneziano (1968), S. Mandelstam (1968) dual amplitudes | DOIs 10.1007/BF02824451; 10.1103/PhysRevLett.21.1724 | BIBLIOGRAPHICALLY VERIFIED | Early dual-model amplitudes | Special-functions lineage for T083–T085 |
| Q7 | Spin-glass canon: Edwards–Anderson 1975; Sherrington–Kirkpatrick 1975; Parisi 1979; Guerra 2003; Talagrand 2006; Panchenko 2013 | DOIs in `bibliography/spin-glasses/README.md` | BIBLIOGRAPHICALLY VERIFIED (+ `SPIN_GLASS_FORMULA_AUDIT.md`, `PARISI_NORMALIZATION_AUDIT.py`) | Spin-glass theory | Established results only — **not** an identification of Q6 with a spin glass |

## 7. Vesica / Jitterbug / 64-TG / teleparallel-mixed-frame seeds (issues #398–#401, #402)

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| V1 | R. W. Gray, "Jitterbug Motion" (2002) | https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf | BIBLIOGRAPHICALLY VERIFIED (URL stable; PDF also in `bibliography/`) | Standard eight-panel Jitterbug kinematics; `V(γ)=√(2/3)EL cos γ` convention to verify | **Primary kinematic source** for #398–#401 |
| V2 | H. Verheyen, "The complete set of Jitterbug transformers…", Computers & Math. with Appl. 17 (1989) 203–250 | DOI 10.1016/0898-1221(89)90160-0 | BIBLIOGRAPHICALLY VERIFIED | Complete Jitterbug transformer analysis | Same |
| V3 | E. A. Matsumoto, H. Segerman, "Geared Jitterbugs", Bridges 2019 | https://archive.bridgesmathart.org/2019/bridges2019-399.pdf | BIBLIOGRAPHICALLY VERIFIED | Geared Jitterbug kinematics | Same |
| V4 | J. Barrallo, F. González-Quintial, S. Sánchez-Beitia, "An Introduction to the Vesica Piscis…", Nexus Network J. 17 (2015) 671–684 | DOI 10.1007/s00004-015-0253-9 | BIBLIOGRAPHICALLY VERIFIED | Vesica geometry in architecture | Vesica phase geometry (#398, #671) |
| V5 | M. M. Baldi, "On a property of the Vesica Piscis" (2020) | DOI 10.5281/zenodo.4273133 | BIBLIOGRAPHICALLY VERIFIED | Vesica property | Same |
| V6 | R. Buckminster Fuller, *Synergetics*, Macmillan (1975), §§608–609 | Book | BIBLIOGRAPHICALLY VERIFIED | Jitterbug/FCC background | Context for 64-TG (#401); **author-framework source, not peer-reviewed math** |
| V7 | NEEDHAM/POLLONI Vesica–Thales geometry docs | `research/POLLONI_NEEDHAM_VESICA_THALES_GEOMETRY.md`, `research/NEEDHAM_C3_TRIGRAM_Q6_VESICA_EQUIVARIANCE_2026-11-24.md` | PROVENANCE VERIFIED (internal) | Internal derivations | Internal lineage T098/T099 |

## 8. Entanglement / emergent geometry / holography comparators

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| E1 | M. Van Raamsdonk, "Building up spacetime with quantum entanglement" | arXiv:1005.3035; DOI 10.1142/S0218271810018529 | BIBLIOGRAPHICALLY VERIFIED | Conceptual entanglement–spacetime link | Comparison only |
| E2 | S. Ryu, T. Takayanagi, PRL 96 (2006) 181602 | DOI 10.1103/PhysRevLett.96.181602 | BIBLIOGRAPHICALLY VERIFIED | RT formula (holographic setting) | Requires defined entropy — cannot import from graph area |
| E3 | B. Swingle, PRD 86 (2012) 065007 | DOI 10.1103/PhysRevD.86.065007 | BIBLIOGRAPHICALLY VERIFIED | MERA/holography | Multiscale graph comparison |
| E4 | T. Faulkner, A. Lewkowycz, J. Maldacena, arXiv:1307.2892 (2013) | arXiv | BIBLIOGRAPHICALLY VERIFIED | Quantum corrections to RT | Comparison only |
| E5 | J. Maldacena, L. Susskind, "Cool horizons…", FoP 61 (2013) 781–811 | DOI 10.1002/prop.201300020 | BIBLIOGRAPHICALLY VERIFIED | ER=EPR proposal | Conceptual comparator |
| E6 | D. H. Lee et al., "Evolving Dark Energy Is Vacuum Energy After All", ApJ 1012 (2026) 172 | DOI 10.3847/1538-4357/aeb9cc; arXiv:2606.20036 | BIBLIOGRAPHICALLY VERIFIED | QCD-vacuum/topological-response cosmology vs data | Adjacent cosmology; not PSU/Q6 gravity |
| E7 | de Mello Koch et al., "Revealing the topological nature of entangled OAM states", Nat. Commun. 16 (2025) 11095 | DOI 10.1038/s41467-025-66066-3 | BIBLIOGRAPHICALLY VERIFIED | Topological entanglement in OAM | Keep separate from OOU interpretation |
| E8 | Facebook-scrape leads: arXiv 2605.28942, 2603.12313v2, 2606.19873, 2607.02280 | arXiv IDs | **UNVERIFIED** — discovery leads only (see `research/QUANTUM_MATTER_EMERGENT_GEOMETRY_LITERATURE_MAP_2026-12-02.md`) | Various | Second-tier queue |
| E9 | Eight-paper shortlist (SymTFT, Rényi defect lines, higher-group statistics, non-Clifford QCA, spinal reflected entropy, reflection positivity, 2D fermionic CFTs, center anomalies) | arXiv IDs in doc 13 §3 / doc 14 §4 | **CONTENT VERIFIED** for 6 (full/partial text), BIBLIOGRAPHICALLY VERIFIED for all 8 | Symmetry/TQFT/lattice-fermion methods | Transfer limits documented per paper in doc 14; none proves a Q6 bridge |

## 9. Sakharov induced gravity / SUSY / heat kernel

| # | Reference | Metadata | Status | What it establishes | Our use |
|---|---|---|---|---|---|
| I1 | A. D. Sakharov, "Vacuum quantum fluctuations in curved space…", Dokl. Akad. Nauk SSSR 177(1) (1967) 70–71 | English transl. Sov. Phys. Dokl. 12, 1040–1041 (1968); separate 1991 reprint DOI 10.1070/PU1991v034n05ABEH002498 — **do not assign 1991 DOI to 1967 original** | BIBLIOGRAPHICALLY VERIFIED | Induced-gravity proposal | Historical starting point; no Q6 field content/regulator specified |
| I2 | B. S. DeWitt, *Dynamical Theory of Groups and Fields*, Gordon & Breach (1965) | Book | BIBLIOGRAPHICALLY VERIFIED | Covariant field theory background | Formal reference; page locators needed |
| I3 | E. Witten, "Constraints on supersymmetry breaking", Nucl. Phys. B 202 (1982) 253–316 | DOI 10.1016/0550-3213(82)90071-2 | BIBLIOGRAPHICALLY VERIFIED | SUSY breaking analysis | Only if genuine SUSY algebra defined |
| I4 | P. B. Gilkey, *Invariance Theory, the Heat Equation, and the Atiyah–Singer Index Theorem*, CRC | Book; edition/page locators to fix | BIBLIOGRAPHICALLY VERIFIED | Heat-kernel coefficients | Coefficient calc for actual Q6 Laplace-type operator — **OPEN calculation** |
| I5 | S. A. Cherkis–Kapustin, see Q4 | — | — | — | — |

**Supertrace rule (carried from doc 13):** graded heat trace `Str(e^{−tD²})`, ordinary `Tr log D`, and superdeterminant are different objects; SUSY cancellation in a supertrace does not automatically yield an Einstein–Hilbert term. Field content, regulator, Seeley–DeWitt coefficient and renormalization must be specified — open for Q6/RGS.

## 10. Quantum-classical dynamics / varying graphs / incompatible defects (bibliography/morphodynamics-quantum)

| # | Reference | Metadata | Status | Our use |
|---|---|---|---|---|
| M1 | F. Gay-Balmaz, C. Tronci, "Evolution of hybrid quantum–classical wavefunctions", Physica D 440 (2022) 133450 | DOI 10.1016/j.physd.2022.133450; arXiv:2112.12144 | BIBLIOGRAPHICALLY VERIFIED | Hybrid QC dynamics |
| M2 | Gay-Balmaz, Tronci, "Koopman wavefunctions…", J. Geom. Mech. 14(4) (2022) 559–596 | DOI 10.3934/jgm.2022019 | BIBLIOGRAPHICALLY VERIFIED | Koopman formulation — relevant to #636 EDMD suite |
| M3 | U. Smilansky, G. Sofer, "Time evolution…on time dependent quantum graphs", J. Phys. A 57 (2024) 065204 | DOI 10.1088/1751-8121/ad1fb6; arXiv:2210.14652 | BIBLIOGRAPHICALLY VERIFIED | Time-dependent graph QM |
| M4 | F. van Dissel, G. Zahariade, "Semiclassical backreaction…", PRD 111 (2025) 065008 | DOI 10.1103/PhysRevD.111.065008; arXiv:2411.19825 | BIBLIOGRAPHICALLY VERIFIED | Backreaction assessment |
| M5 | M. Amar, J. Matias, M. Morandotti, E. Zappale, "Periodic homogenization…structured deformations", ZAMP 73 (2022) 173 | DOI 10.1007/s00033-022-01817-6 | BIBLIOGRAPHICALLY VERIFIED | Morandotti lineage (#109) |
| M6 | A. C. Barroso, J. Matias, M. Morandotti, D. R. Owen, "Explicit Formulas for Relaxed Disarrangement Densities…", Memocs 5(2) (2017) 163–189 | DOI 10.2140/memocs.2017.5.163 | BIBLIOGRAPHICALLY VERIFIED | Same |
| M7 | P. Cesana, L. De Luca, M. Morandotti, "Semi-discrete modeling…wedge disclinations and edge dislocations…", SIAM J. Math. Anal. 56(1) (2024) 79–136 | DOI 10.1137/22M1523443; arXiv:2207.02511 | BIBLIOGRAPHICALLY VERIFIED | Incompatible kinematics — conceptual link to Q6 torsion |
| M8 | P. Cesana, E. Fabbrini, M. Morandotti, "Variational formulation of planar linearized elasticity with incompatible kinematics", J. Elasticity 157 (2025) 71 | DOI 10.1007/s10659-025-10161-5; arXiv:2503.18053 | BIBLIOGRAPHICALLY VERIFIED | Same |

## 11. Ratti vacuum-extraction dossier (`research/FDT_RATTI_BIBLIOGRAPHY_AND_CRITICAL_INTEGRATION.md`)

- Documents D1–D7 (2007–2010, author documents; University of Pavia attribution): **PROVENANCE VERIFIED** as a reconstructed corpus; originals not all present; page-level audit explicitly disclaimed.
- Standard-physics references cited therein (Casimir, Lamb shift, pair production, gravitomagnetism/Tajmar): **BIBLIOGRAPHICALLY VERIFIED** as phenomena; **do not** validate Ratti's mechanism.
- Status: critical case study for vacuum-energy claims; **no transfer** to FDT/RGS–PRISM without quantitative map + independent measurement.

## 12. Exploratory / non-standard annex (UNVERIFIED or author-claims — never premises)

| Lead | Status | Note |
|---|---|---|
| Harari–Shupe rishon papers (Harari 1979 PLB 86:83; Shupe 1979 PLB 86:87; Harari–Seiberg 1981/1982 NP B 204:141; Elbaz 1986 PRD 34:1612) | BIBLIOGRAPHICALLY VERIFIED | Historical composite-model proposals; no Q6/rishon identification proved |
| Manuel Alfaro, Medium FDT/LQG essays (14 Sep 2025 + installments) | PROVENANCE VERIFIED (URLs recorded) | Author-posted essays, not peer-reviewed; audit vs primary LQG definitions required |
| Manuel Álvaro parastatistics reference | **UNVERIFIED** — identity/title unresolved; do NOT conflate with Alfaro | Source-recovery task |
| Massimo Corbucci titles (9 works, 1998–2022) | **UNVERIFIED** — titles recalled, primary records incomplete | Author-claims dossier |
| Haramein/PSU, Schwarzschild Proton, Connected Universe, Haramein–Rauscher metric | **UNVERIFIED** — editions/publication status pending | Non-standard hypotheses |
| Pier Luigi Ighina "Legge del Ritmo"; Fran De Aquino *Gravitational Energy Control*; Fabio Mosca; Edward Leedskalnin *Magnetic Current* | **UNVERIFIED** mixed — Ighina compilation page exists; others need primary copies | History-of-ideas only |

## 13. Gaps and required next verification steps

1. **P10/P11**: fix Golmankhaneh–Pellis–Zingales metadata; enumerate Pellis SSRN/RG items as separate versioned records.
2. **Ehresmann 1950 (C8)**: no DOI — cite collected volume precisely or substitute Kobayashi–Nomizu §II.7 for the transformation law.
3. **Gilkey (I4)**: fix edition and page locators before quoting heat-kernel coefficients.
4. **E8/arXiv leads**: verify titles/authors/versions before any citation.
5. **Manuel Álvaro**: recover exact reference or drop.
6. **All "CONTENT VERIFIED" claims** mean text inspected, not proof re-derived; a referee-level pass remains open per doc 13 §6 phases.

## 14. What this bibliography does NOT establish

No listed source proves: the Q6→continuum limit, the Cartan field equations on Q6, the `K_e^{pair}=K_e^{Palatini}` identity, the κ7/DH action as a physical coupling, any Pellis-operator identification, or any physical interpretation (wormhole, gravity, PSU, α). Bibliographic completeness is not evidence for the model.
