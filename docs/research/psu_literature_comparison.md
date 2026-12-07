# PSU literature comparison — Haramein lineage vs Mathieu 2026 vs our corpus

**Date:** 2026-12-07 · **Status:** research audit, evidence-tagged · **Scope:** external PSU literature vs the RGS–PSU corpus in `theorem` and `rgs-qlg-quaternion-bridge`. No claim in this document upgrades a conjecture to a theorem; every external claim is tagged by what it actually is.

## 0. Repository status of the sources

- The Mathieu 2026 PDF (*Unified Geometric Origin of Mass … Observer's Cost*, dated 2026-03-02, pdfTeX) exists **only** as a local file (`~/Scaricati/…Observer's Cost.pdf`); it is **not tracked** in `theorem` (`git ls-files "*.pdf"` shows no PSU/Zenodo document outside `archive/` and `bibliography/`) nor in `rgs-qlg-quaternion-bridge`. The earlier `Origin_of_mass_publication-Zenodo-20231114.pdf` (Haramein–Guermonprez–Alirol 2023) is likewise local-only. Whether "main" meant `theorem` or `rgs-qlg-quaternion-bridge`: **neither contains these PDFs**; both are Downloads-folder artifacts.
- Zenodo deposits of the Lux Ferox collective (DOIs 10.5281/zenodo.18714143, .18890747, .19003298, .19134393) describe a five-layer program (L0 Planck substrate → L4 civilizational) with an explicit epistemic taxonomy (MEASURED / ESTIMATED / EXTRAPOLATED / SPECULATIVE / STRUCTURAL) — methodologically closest to this register's evidence policy.

## 1. Genealogy and claim-by-claim audit

### 1.1 Haramein–Rauscher 2005 — *The Origin of Spin* (Noetic Press proceedings)

N. Haramein & E.A. Rauscher, "The origin of spin: A consideration of torque and Coriolis forces in Einstein's field equations and grand unification theory", in R.L. Amoroso, B. Lehnert & J.-P. Vigier (eds.), *Beyond the Standard Model: Searching for Unity in Physics*, The Noetic Press, 2005, pp. 153–168 (Citeseer doi:10.1.1.518.5884).

- **Content:** torque and Coriolis-force terms added to Einstein's field equations; modified Kerr–Newman metric; a "U4 space" (four copies of U(1)) as modified metrical space; an **unsymmetric affine connection** invoked to preserve the equivalence principle; S³–SU(2) and S⁴ octahedral/cubeoctahedral GUT groups mentioned.
- **Status:** conference proceedings (Noetic Press), not a peer-reviewed journal; no derivation of the added terms from an action. The *mathematical* hook is real but standard: an unsymmetric connection is precisely the torsion degree of freedom of Einstein–Cartan/Palatini gravity — except that in EC the torsion is sourced algebraically by the spin current (Sciama–Kibble), whereas HR2005 posits torque/Coriolis terms without a spin-current source. The U4 = (U1)⁴ structure rhymes with PSU phase counting but is asserted, not derived. The cubeoctahedron reference resonates with our T155/T156 polyhedral chain at the level of shared vocabulary only.
- **Relevance to us:** the unsymmetric-connection ↔ torsion link is exactly T176 territory (independent `ω^±`, obligation O3/O4). Citable as *speculative motivation* for why two independent connections might carry physical degrees of freedom — not as evidence.

### 1.2 Haramein 2013 — *Quantum Gravity and the Holographic Mass* (PSIJ 3(4):270–292)
### 1.1 Haramein 2013 — *Quantum Gravity and the Holographic Mass* (PSIJ 3(4):270–292)

- **Content:** PSU = sphere of radius \(\ell_P/2\); counts \(\eta=A/A_{PSU}\), \(R=V/V_{PSU}\), ratio \(\Phi=\eta/R\); used to argue for Schwarzschild mass and proton mass from PSU counting.
- **Status:** geometric *definitions* plus algebraic ratios. The identification of a Planck-volume sphere with a physical oscillator is a **model ansatz**, not a derived degree of freedom. No dynamical equation is solved.
- **Our relation:** the PSU-as-counting-device idea survives in our corpus only as a *model variable* inside Anti-Twin/Q-ball constructions ([PSU–Anti-Twin dossier](PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md)); it is never promoted to a mass formula.

### 1.3 Haramein et al. 2019 — *Resolving the Vacuum Catastrophe* (JHEPGC 5:412–424)
### 1.2 Haramein et al. 2019 — *Resolving the Vacuum Catastrophe* (JHEPGC 5:412–424)

- **Content:** PSU-counting applied to vacuum energy density; the authors themselves note the surface entropy is normalized **without** the Bekenstein–Hawking \(1/4\), giving ~5× the BH value — a normalization ambiguity, not a derivation.
- **Status:** the discrepancy is structural (definition of \(\eta\)), exactly the kind of convention issue our register requires be stated per formula.

### 1.4 Haramein–Guermonprez–Alirol 2023 — *Origin of Mass and the Nature of Gravity* (Zenodo 8381115)
### 1.3 Haramein–Guermonprez–Alirol 2023 — *Origin of Mass and the Nature of Gravity* (Zenodo 8381115)

- **Content:** PSU as vacuum harmonic oscillator, \(E_0=\tfrac12\hbar\omega_{PSU}=m_Pc^2\), \(\omega_{PSU}=2c/\ell_P\); spherical bubble creation/annihilation picture.
- **Status:** the oscillator identification is an **ansatz inserted by hand**; \(\omega_{PSU}=2c/\ell_P\) follows from the definition, it is not a solution of any field equation. Dimensional analysis only.

### 1.5 Mathieu 2026 — the unified manuscript (local PDF, March 2 2026)
### 1.4 Mathieu 2026 — the unified manuscript (local PDF, March 2 2026)

Read directly. Structure: §PSU substrate → §spin foam/MERA → §ZPE–KLD duality → §Observer's Cost → §Quadrivial Stack → falsifiable predictions.

| Claimed implication | What the text actually does | Status |
|---|---|---|
| \(\rho_{vac}\) screened at \(\lambda_p=\ell_p/4\) recovers Schwarzschild | Defines screening coefficients \(\eta_\lambda=16(\lambda_p/\ell)^2\); algebraic rearrangement of definitions yields \(M=rc^2/2G\) | **CONDITIONAL/DEFINITIONAL** — recovers the *formula*, not the dynamics; no field equation is solved |
| Second screening at \(r_p\) yields \(m_pc^2=938\) MeV | Black-body estimate \(E=\sigma T_\lambda^4 A\tau_p\) with inserted temperatures/areas | **NUMERICALLY TUNED MODEL** — order-of-magnitude coincidence engineered by choice of \(T_\lambda\); not a derivation |
| Colour force \(F_s\approx4.54\times10^4\) N "in excellent agreement" | Cascade of ratios through the same screening factors | **MODEL OUTPUT** — depends entirely on the PSU normalization inherited from Haramein |
| \(\rho_{crit}=3H_0^2/8\pi G\) at universe horizon | Same screening ratio applied at cosmological scale | **EXTRAPOLATION** — assumes the mechanism scales unchanged over 60 orders of magnitude |
| Spin Foam–MERA substrate "necessarily generates" three descriptions (Janus time, lattice universe, brane) | Writes the standard EPRL vertex amplitude, a MERA isometry, Page–Wootters clock decomposition | **CONDITIONAL** — each projection requires its own hypotheses (clock Hamiltonian, coarse-graining limit, junction conditions) which are stated but not proved; "obligatory/necessary" overstates conditional modeling |
| Observer's Cost theorem (Thm 5): no biological neural architecture can interface with Planck substrate | \(\dot Q_{req}\sim f_P\cdot S_{bulk}\sim10^{43}\) bits/s vs metabolic \(\sim10^{16}\) bits/s | **ROUGH ESTIMATE, not theorem** — \(f_P\) and \(S_{bulk}\) are not derived from a defined physical process; the Pennes bio-heat bound (no diffusion, \(\delta V=10^{-18}\mathrm{m}^3\)) is a worst-case toy estimate. The 10²⁷ gap is an order-of-magnitude argument dressed as a proof |
| Landauer bound \(W_{min}=k_BT\ln2\cdot S_{total}\) | Standard Landauer principle applied to \(S_{total}=D_{KL}\) | **STANDARD** — correct as stated, but its *application* to a generative-model anomaly score is a modeling choice |
| Falsifiable predictions (neuro-calorimetry, MAGIS-100/MIGA, PIXIE) | Three experimental targets named | **OPEN** — TRL 3 on synthetic Gaussian mixtures only; no real-data validation yet |

**Net assessment of Mathieu 2026:** a competent *synthesis* of standard machinery (EPRL spin foam, MERA, Page–Wootters, Landauer, Pennes bio-heat) wrapped around the PSU screening-ratio formalism inherited from Haramein. The novel content is (a) the two-step screening construction for the proton mass and (b) the Observer's Cost bound. Neither is proved at the level the text claims: the mass "derivation" is a chain of definitions whose numerical agreement is engineered by normalization choices, and the Observer's Cost bound rests on an undefined information-flow rate. The paper's own Zenodo taxonomy would label most of these EXTRAPOLATED/SPECULATIVE; the manuscript prose is stronger than its evidence.

## 2. Where our corpus actually stands

| Programme element | Our status | Their status |
|---|---|---|
| Q6/FEEC spectral structure | **PROVED/EXACT** (T173: adjacency-polynomial masses, rational certificates, antipodal intertwining T174) | not addressed |
| Discrete gauge structure | **NUMERICALLY VERIFIED** (T174: central \(\mathbb Z_2\) covariance, Wilson action T175 engine validated) | not addressed |
| PSU as geometric substrate | model variables inside audited constructions (Q-ball, Anti-Twin, carrier connection) — each with its own audit | asserted as physical substrate |
| Mass formulas | none claimed | claimed (engineered, see §1.5) |
| Mass formulas | none claimed | claimed (engineered, see §1.4) |
| Observer/information bounds | none claimed | claimed (order-of-magnitude estimate) |
| Cartan/connection on discrete complex | proposal + identities audited ([Discrete Cartan Q6–PSU proposal](DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md)); curvature/torsion/Bianchi obligations open | spin-foam holonomies assumed, not constructed on a certified complex |
| Epistemic labeling | register enforces PROVED/CONDITIONAL/NUMERIC/CONJECTURE per item | Zenodo taxonomy exists but manuscript overstates |

## 3. What a real PSU–FEEC bridge would require

If the programme wants the Haramein/Mathieu PSU concept to connect to our certified structures, the missing links are:

1. **A definition of PSU on a discrete complex** — e.g. as plaquette/vertex weights in the Wilson or FEEC action, not as a continuum sphere. Candidate: PSU count \(R\) ↔ face count weighted by holonomy; surface count \(\eta\) ↔ boundary edges of a region. This is *constructible* on Q6 and refinements.
2. **A dynamical equation** — the screening mechanism currently has no equation of motion; the natural candidate is the Wilson action (T175) or the FEEC Hodge operator (T173), but the map PSU→coupling constant must be derived, not fitted.
3. **The Observer's Cost bound** — requires a defined physical process for \(\dot Q_{req}\); Landauer applies to *defined* erasure channels, not to unspecified "information exchange with the substrate".
4. **Spin Foam–MERA on Q6** — the EPRL amplitude needs a 2-complex with face/edge labels; our Q6 2-skeleton (b1=0, b2=111) is a valid carrier, but the amplitude's semiclassical limit on this complex is uncomputed.

## 4. Bottom line

The external PSU literature is a *research program in progress* whose strongest rigorous component is standard quantum-gravity machinery (EPRL, MERA, Page–Wootters, Landauer) used correctly at the level of definitions. Its distinctive claims (PSU→mass, Observer's Cost) are **not theorems** by the standards of this register. Our certified results (T173–T175) are complementary: they supply exactly the kind of finite, checkable substrate (complex, masses, gauge covariance, homology) on which a *derived* version of the PSU program could eventually be built — but the bridge does not exist yet and no part of it should be cited as established.
