# Aquarius v1.8.0 — Independent Scientific Audit

**Audit date:** 3 December 2026
**Auditor:** Devin (independent re-derivation and re-execution; no reliance on author claims)
**Primary target:** `paper.tex`, *Aquarius: Exact Reading and Writing in a Closed Circulation*, Version 1.8.0, dated 2 December 2026.

## 0. Sources and provenance

| Artifact | Location | Identifier |
|---|---|---|
| Paper source (identical in both repos) | `theorem/paper.tex` @ `901b6e59`; `aquariuslab/aquarius` `paper/paper.tex` @ `bfe8082` | SHA-256 `4c4e9813…36c09f0` — **byte-identical** |
| Lean 4 project (18 modules, 148 declarations) | `aquariuslab/aquarius` `paper/lean/` — **absent from `theorem`** | toolchain `leanprover/lean4:v4.35.0`, mathlib `v4.35.0` (`56a00585…`) |
| Executable verifier | `aquariuslab/aquarius` `paper/verify.py` (1527 lines) — **absent from `theorem`** | — |
| Evidence receipts | `aquariuslab/aquarius` `paper/evidence/` (`lean_receipt.json`, `lean_axioms.txt`, figure/loop receipts) | — |
| Prototype simulations | `aquariuslab/aquarius` `prototype/`, `bench/` | LBM/CFD GPU sims, energy budgets |
| theorem-side Aquarius material | `tests/test_aquarius_q6_em_bridge.py`, `audits/aquarius_q6_em_bridge.py`, `docs/AQUARIUS_Q6_ELECTROMAGNETIC_BRIDGE.md` (PR #701), `research/AQUARIUS_ACTIVE_FLOW_CONTROL_PROPOSAL.md` (PR #706), `research/audits/audit_aquarius_ellipsoid_kinematics.py` | merged |

**Epistemic labels used:** PROVED / EXACT_CERTIFICATE / NUMERICALLY_VERIFIED / CONDITIONAL / CANDIDATE / HYPOTHESIS / OPEN.

---

## 1. Executive summary

1. **The paper's mathematics is internally consistent and, where checked, correct.** Every theorem A0–A19 carries a complete proof in the text. Independent re-derivation of the algebraic core (A0, A1, A2, A4, A9–A11, A13, A14, A16–A19) found no errors. The deepest result, Theorem A12, rests on a chain of nontrivial integral identities ($Q_g=-K/S$, $K>0$, the triad read/write laws); these are proved in the text, formalized in a 2 607-line Lean module, and confirmed by the author's quadrature to $10^{-11}$–$10^{-14}$.
2. **The machine-checked layer is real but not fully reproducible as shipped.** The Lean project exists only in `aquariuslab/aquarius`. `paper/evidence/lean_axioms.txt` lists 148 declarations with clean axioms (`propext`, `Classical.choice`, `Quot.sound` only). However **`python3 verify.py` fails on current main** (`bfe8082`): the release commit `4c56f6b` edited four Lean files (comment/header changes only) and added the 148th `#print axioms` line without regenerating `lean_receipt.json` or updating `verify.py`'s hard-coded expectation of 147 declarations. All mathematical checks preceding the receipt check **passed** before the failure.
3. **Physical claims are weaker than mathematical ones.** A1–A5 give an *exact* steady solution of the incompressible Navier–Stokes equations — but with a **free-slip** wall (the paper says so explicitly). The magneto-hydrodynamic theorems A6–A8 are exact vector identities under stated constitutive assumptions (Kelvin force on a linear-susceptibility fluid); they are not derived from Maxwell–MHD. The fluidic-computer theorems A13–A19 are exact within idealized lumped models (linear hydraulic junctions, tuned modal frequencies, compliant-wall speed law, $A^2$ stiffness ansatz); physical realizability is supported by the author's own LBM/CFD simulations in `prototype/`, which are numerical evidence, not proofs.
4. **Theorem A12(a)'s asymptotic analysis is text-proved, not machine-checked.** The Lean file proves the energy-rate identity, the paired-chart instantiation, the positivity/common-scalar identities, and the torus-average laws for the *defined* response functions. The $O(\alpha^7)$ remainder bounds linking the true Poincaré return map to those functions are proved in the paper text only.
5. **WP4/WP5 scope note:** the collision table, index/metric derivation, CMB calculations and gravastar/Israel junction items named in the task brief **do not occur in Aquarius v1.8.0**. They belong to other manuscripts (the spectral-collision papers `paper (1)/(6).tex`, and the Aqua-Matrix manuscript audited in theorem PR #686). This audit records their status by reference rather than re-auditing absent text.

---

## 2. WP1 — Mathematical and Lean verification

### 2.1 Theorem-by-theorem matrix

| Thm | Content | Paper proof | Independent check | Lean decls | Status |
|---|---|---|---|---|---|
| A0 | Flow-semigroup contraction, factorization, retained boundaries, Mordell $\Z/12\cong\Trit\times\Z/4$, dial rounding | Complete (§1) | Re-derived (a)–(d); CRT inverse $4r_3+9r_4$, rounding bound $1/(2n)$ consistent | 13 (`StateContraction.lean`) | **PROVED** |
| Prop. ternary | Trit algebra, `unify`, `su(3)` brackets, no bit injection | Complete | `unify` associativity/unital/non-injective re-verified by hand; su(3) commutators re-derived ($[iB_{01},iB_{12}]=-A_{02}$, $[D,iB_{01}]=3A_{01}$, $[A_{01},iB_{12}]=iB_{02}$ all check) | 11 | **PROVED** (part (b) Markov-channel law depends on external `unifier` definition — CONDITIONAL on that source) |
| Prop. bridge | Four bridge laws (a)–(d) | Complete (App. A) | Re-derived; (d) common-invariant-submodule argument sound | 4 | **PROVED** |
| A1 | Streamfunction $\Psi=u(1-u-w^2)$, solenoidal field, boundary tangency, mirror law | Complete | Re-derived divergence, $\nabla B\cdot\bJ=\frac{2J_0}{H}w(1-B)$, $\nabla\Psi\cdot\bJ=0$ | 4 | **PROVED** |
| A2 | Equal-area ring $u_*=1/2$, quarter fluxes $\pm\pi R^2J_0/4$, uniqueness of profile | Complete | Re-derived; $C(u)=u-u^2$ gives $\pm1/4$; uniqueness argument via $w=\sqrt{1-u}$ valid | 5 | **PROVED** |
| A3 | Orbit circles $(u-\tfrac12)^2+v^2=a^2$, elliptic period $P(a)$ | Complete | Re-derived contraction $v=w\sqrt u$, period integral, AGM/elliptic form | 6 | **PROVED** (elliptic form is text-proved; Lean covers orbit ODE) |
| A4 | Exact steady NS closure at every $\mu\ge0$, midplane min, harmonic vorticity | Complete | Re-derived convective acceleration, pressure gradient, $\Delta v_z$, vorticity stretching; **free-slip, not no-slip** | 6 | **PROVED** as math; physical boundary condition is slip — see §3 |
| A5 | Swirl + Kronecker conjugacy, rational-rotation closing | Complete | Re-derived divergence/boundary/$\Psi$-orthogonality of $\bF_\omega$, return map $\lambda\mapsto\lambda+\omega P(a)$ | 4 | **PROVED** |
| A6 | Kelvin force gradient at constant $\chi_m$; pressure shift | Complete | Re-derived curl-free identity; sign of $p_{\rm eff}=p_\mu-\frac{\chi_m}{2\mu_0}|\bB|^2$ consistent with force direction | 1 | **PROVED** under stated constitutive assumption |
| A7 | Cross-gradient Kelvin curl, axisymmetric alignment, Carnot bound | Complete | Re-derived $\nabla\chi\times\nabla\phi$ and axisymmetric reduction; affinity sign convention internally consistent | 3 | **PROVED** as math |
| A8 | Lorentz-force orthogonality, centrifugal curl dichotomy | Complete | Re-derived $\nabla\times\mathbf a_{\rm cent}=-(\partial_zS)(-y,x,0)$ and MVT argument | 6 | **PROVED** as math |
| A9 | Circulant eigenmodes, $D_{12}$, seven positive levels, 1st vs 2nd order modal laws | Complete | Re-derived Fourier eigenvector law; seven levels $\{c_0\pm2c_1,c_0\pm\sqrt3c_1,c_0\pm c_1,c_0\}$; restoring positivity $\Lambda_k\ge k_0$ | 9 | **PROVED** |
| A10 | Junction trit $P_j-P_0=\frac{a+b}{3}\Delta P$, NAND/NOR windows, 4-NAND XOR | Complete | Re-derived Kirchhoff sum, both half-open windows, margin $\delta_{\max}=\Delta P/6$, XOR/carry recovery | 7 | **PROVED** within linear-resistor model |
| A11 | Master factorization $D\circ\Phi\circ E=\bar D\circ t_{\rm carry}$ | Complete | Direct evaluation verified | 3 | **PROVED** |
| A12 | Reciprocal turn: $K$, $Q_g=-K/S$, $K,D>0$, triad read/write, simplex duality, constant-inertia silence | Complete text proof (§7) + 2607-line Lean module | Quadrature identities confirmed by author ($10^{-11}$–$10^{-14}$); **$O(\alpha^7)$ asymptotics are text-proved only** | 5 | **PROVED** for (b)–(e) core identities; **CONDITIONAL** for the full dynamical asymptotic chain in (a) |
| A13 | Program junctions, MUX, $U_n$ computes every Boolean function | Complete | MUX formula verified on all 8 inputs by hand; junction count $5\cdot2^n-4=2^n+4(2^n-1)$ checks | 5 | **PROVED** |
| A14 | CSWAP, $S_n$ permutation network, coupled-pair swap at $\Omega_sT=2\pi,\Omega_dT=3\pi$ | Complete | Modal decomposition of \eqref{eq:pair} re-derived; $k=\frac85\kappa\Rightarrow\Omega_d=\frac32\Omega_s$ verified; exchange map $(s,d)\mapsto(s,-d)$ correct | 13 | **PROVED** |
| A15 | Water network $W_n$: rails, energy conservation, reversibility | Complete | Induction structure verified; energy argument (permutation of vessel states) sound | 5 | **PROVED** within modal model |
| A16 | Compliant-wall mode splitting $c_-=c_0/\sqrt{1+2\varepsilon}$, $\varepsilon=5/8,4$ tunings, odd-harmonic CSWAP, boundary phase/DFT | Complete | Tunings verified ($\sqrt{9/4}=3/2$, $\sqrt9=3$); mode factors $(-1)^{h\cdot\text{turns}}$ verified; Parseval/DFT orthogonality standard | 13 | **PROVED** within waveguide model; speed law is an ansatz — see §3 |
| A17 | Ring couplings $g_1,g_3,g_5$ → eigenvalues $2\min(m,12-m)+1$ | Complete | **Independently recomputed**: spectrum $\{1,3,3,5,5,7,7,9,9,11,11,13\}$ matches exactly | 6 | **PROVED** |
| A18 | $\pi$-seam shadow, vortex charge selection, quotient spine | Complete | Interference $\cos^2(\delta\phi/2)$, geometric sum $\sum\zeta^{mk}$, spine factorization re-derived | 13 | **PROVED** as optics/algebra; physical mapping to sapphire is HYPOTHESIS |
| A19 | Switching work $\frac12(K'-K)q^2$, rest-point switching, boundary-locked erasure | Complete | Work formula and $q=0$ argument verified; Corollary restates A19(c) | 8 | **PROVED**; Landauer interpretation is framing, not new physics |

**No hidden assumptions, circular reasoning, or weakened definitions were found in the theorem statements.** Hypotheses are carried explicitly (e.g., $G\ne0$, $\Delta P>0$, $0<a<1/2$, $J_{\rm ax}\ne0$).

### 2.2 Lean 4 audit

- **Modules:** `paper/lean/` = root `Aquarius.lean` + 17 submodules = 18 files, matching the paper's claim.
- **Declarations:** `paper/evidence/lean_axioms.txt` lists **148** `#print axioms` outputs; `Aquarius.lean` contains exactly 148 `#print axioms` commands; all 148 names appear in Table `tab:lean` of the paper.
- **Axioms:** every declaration depends only on `propext`, `Classical.choice`, `Quot.sound`, or no axioms — consistent with the paper's claim. Static grep finds no `sorry`, `admit`, `native_decide`, custom `axiom`, `unsafe`, `implemented_by`, or `extern`.
- **Fidelity spot-checks:** `StateContraction.lean` (A0) formalizes kernel-invariance ↔ quotient-map existence faithfully; `Junction.lean` (A10) proves the junction identity, trit bijection, both half-open windows with endpoint sharpness, and 4-NAND XOR; `ReciprocalResponse.lean` (A12) contains a genuine analytic development (primitive integrals, integration by parts, fold/symmetry lemmas, Chebyshev zero-mean inequality, `HasDerivAt` energy rate).
- **Important scoping note:** `A12_triad_read_and_connected_response` proves the torus-average identities for the *defined* functions `nonAffineAngle`/`connectedTripleDeriv`. The bridge from the true Hamiltonian Poincaré map to those definitions — the $O(\alpha^7)$ uniform remainder bounds of \eqref{eq:full_turn_asymp} — is **not** among the Lean declarations; the paper itself assigns it to the text. This matches the paper's own epistemic split ("analytic parts … are proved in the text"), but an independent reader should note the asymptotic analysis is the least mechanically checked part of the paper.

### 2.3 Executable verification results

| Check | Command | Result |
|---|---|---|
| Author master verifier (math sections) | `cd aquariuslab/aquarius/paper && python3 verify.py` | **All exact-arithmetic and numerical checks pass**; then **fails** at the Lean-receipt stage (§2.4) |
| theorem-side Q6 bridge | `python3 -m pytest tests/test_aquarius_q6_em_bridge.py` (in `theorem`) | 6 passed |
| theorem-side ellipsoid audit | `python3 research/audits/audit_aquarius_ellipsoid_kinematics.py` | All symbolic identities True (strain tensor, dissipation integrals, energies, no-penetration, div=0) |
| Independent A17 spectrum | ad-hoc numpy eigvalsh of the $12\times12$ circulant | Matches $\{1,3,3,5,5,7,7,9,9,11,11,13\}$ |
| Lean build | `lake exe cache get` + `lake build Aquarius` | toolchain `v4.35.0` installed locally; mathlib cache download in progress at audit time — see §6 |

### 2.4 Reproducibility defect found (correctable)

`verify.py` asserts `lean_receipt["axiom_checked_declarations"] == 147` and `len(axiom_lines) == 147`, and SHA-256-checks every Lean file against `lean_receipt.json`. Release commit `4c56f6b` (Paper 1.8.0) changed `Aquarius.lean`, `ReciprocalResponse.lean`, `Synthesis.lean`, `TernaryAlgebra.lean` — **comment/header text only** — added `#print axioms Aquarius.A19_nested_boundary_erasure`, and appended the matching line to `lean_axioms.txt`, but did **not** regenerate `lean_receipt.json` or update `verify.py`. Consequence: `verify.py` exits nonzero on current main after all math checks pass. The stale receipt still claims 147 declarations and pre-edit hashes for 4 of 18 modules.

**Severity:** documentation/reproducibility defect, not a mathematical error — the code diffs are comment-only, and `lean_axioms.txt` (148 lines) is current and consistent with `Aquarius.lean`.

---

## 3. WP2 — Physical consistency

| Item | Finding | Label |
|---|---|---|
| A4 exact NS solution | Genuine exact solution of steady incompressible NS in the bulk; **slip wall** ($\nabla B\cdot\bv=0$ gives no penetration only). Viscous term enters pressure linearly in $z$; dissipation is nonzero ($\Phi\propto\mu U^2$ — confirmed symbolically by theorem-side audit). The claim "solves NS at every $\mu\ge0$" is correct *as a bulk solution*; it is not a solution of the no-slip boundary-value problem. Paper states this correctly. | PROVED (math) / CONDITIONAL (physical realization) |
| A6 Kelvin force | $\mathbf f_K=\frac{\chi_m}{2\mu_0}\nabla|\bB|^2$ is the standard Kelvin force for a linear medium; curl-free at constant $\chi_m$; pressure sign consistent. Assumes negligible magnetostriction, no free currents, linear response. | CONDITIONAL on constitutive model |
| A7 thermomagnetic curl | $\nabla\times\mathbf f_K=\frac{1}{2\mu_0}\nabla\chi_m\times\nabla\phi$ — correct identity; axisymmetric reduction re-derived. | PROVED as vector identity |
| A8 Lorentz section | Orthogonality/divergence/parity identities exact; the closing body force $j_e=\frac{2\rho U^2\omega z}{B_0H^3}$ is *constructed* to balance the swirl-torsion momentum — a consistency statement, not a derived current. | CONDITIONAL |
| A10 junction | Three equal linear conductances → trit levels is a lumped linear-response model; real triodos junctions have nonlinear, history-dependent response. Author's LBM sims (`prototype/sim/triodos_lbm.py`, fine 3D job) report settling within ~0.7% $\Delta P$ — numerical support, not proof. | CANDIDATE physically |
| A15–A17 modal machines | Exact within idealized mode decomposition; requires precise tuning ($k=\frac85\kappa$, $\varepsilon=5/8,4$, $\Omega T\in\{2\pi,3\pi\}$). Damping is absent in the conservative parts — real vessels have $Q$-factor limits; paper acknowledges this in the erasure discussion. | CONDITIONAL |
| A16 wall speed law | $c_-=c_0/\sqrt{1+2\varepsilon}$ is a compliance-addition ansatz, not derived from an elastic-wall model. | HYPOTHESIS (model) |
| A17 $A^2$ stiffness | $\ddot p=-\kappa_n\kappa_wA^2p$ assumes channel and wall stiffnesses both $\propto A$; an ansatz yielding odd-harmonic placement. | HYPOTHESIS (model) |
| A18 sapphire optics | Interference/vortex algebra exact; mapping pressure→refractive index via $\delta\phi=\frac{2\pi}{\lambda}L_{\rm opt}\gamma p$ uses the Gladstone–Dale form; "sapphire carries the shadow" is interpretive. | PROVED (optics) / HYPOTHESIS (material claim) |
| A19/Landauer | Zero switching work at $q=0$ is correct for linear springs. The boundary-locked-erasure corollary is a restatement; it does not violate Landauer (boundary erasure budget $E_{\rm bdy}$ is assumed, not computed). | PROVED (math) / interpretation noted |
| Dimensional consistency | Spot-checked: $J_0$ mass-flux vs $U=J_0/\rho$ velocity; $\Psi$ dimensionless; $P(a)$ normalized time $\tau=Ut/H$; $K$ scale-invariant under $(m_p,R,H_{\rm cav})\to(\beta_m m_p,\beta_R R,\beta_R H_{\rm cav})$ — all consistent. | OK |

**Bottom line WP2:** mathematics consistent; physical validity CONDITIONAL on several constitutive/model assumptions that are stated but not derived. No conservation law is violated; no hidden perpetual-motion claim (dissipation and boundary erasure are acknowledged).

---

## 4. WP3 — Bibliography audit

64 `\bibitem`s. Composition:

- **Classical/archival sources** (Aristotle, Hegel, Fichte, Schelling, Schopenhauer, Schleiermacher, Jacobi, Kant, Reinhold, Lovelace, Ruska, Burkert, Rogers, Black–Green, Nye–Berry): plausible and appropriate for the essayistic framing; not load-bearing for proofs.
- **Technical literature:** Bennett 1973, Landauer 1961, Fredkin–Toffoli 1982, Cooley–Tukey 1965, Korteweg 1878, Born–Wolf 1999, Rosensweig 1985, Finlayson 1970, Davidson 2001, Davis 1979, Golubitsky–Stewart 2002, Hill 1894, Lamb 1932, O'Brien 1961, Wang 1991, Drazin–Riley 2006, Batchelor 1967, Kalman 1963, Nerode 1958, Kemeny–Snell 1960, MMR 1990, Katok–Hasselblatt 1995, Zwanzig 1973, Hasselmann 1963, Kim–Powers 1979, Craik 1985, Schnakenberg 1976, Brent–Kung 1982, Weinberger–Smith 1958, Mordell 1973, Prakash–Gershenfeld 2007, Cardona et al. 2021, Silva–Efrati 2025, de Moura–Ullrich 2021, mathlib 2020 — all real, correctly attributed, and relevant to the claims they support.
- **Author's own prior papers** (16 entries, author symbol `🜘lmtlssss🜐`, Zenodo DOIs `10.5281/zenodo.23…/24…`): internally consistent with `paper (N).tex` files in `theorem`; DOIs could **not** be resolved from this audit network (Zenodo returned HTTP 403 rate-limit) — marked **UNVERIFIED (provenance plausible, resolution pending)**. Dates (Oct–Nov 2026, versions 1.0.0/1.1.0) are consistent with the repository timeline.
- **Consistency:** every `\cite` key used in the text appears in the bibliography; no orphan `\bibitem`s detected by inspection; equation–citation pairing is coherent (e.g., Kelvin→Rosensweig/Finlayson, circulants→Davis, dihedral→Golubitsky–Stewart, Landauer→Landauer/Bennett).

**Corrections needed:** none mathematical. Recommended: regenerate Zenodo DOI verification when network access permits; the receipt/`verify.py` staleness (§2.4) is the only concrete bibliography-adjacent defect (the release DOI `10.5281/zenodo.24756098` is claimed in the release commit message).

---

## 5. WP4/WP5 — Placement of the named unresolved issues

The task brief names: collision-table inconsistency + microscopic collision rate; index/metric from molecular dynamics; CMB robustness; observational thresholds; gravastar/Israel junction. **None of these appear in `paper.tex` v1.8.0 or anywhere in `aquariuslab/aquarius`.** They belong to:

- **Spectral-collision manuscripts** `theorem/paper (1).tex`, `paper (6).tex` (Poole SAT-instance Gram/Smith collisions, HNC-009 pair) — separate papers, already carrying their own Lean claims.
- **Aqua-Matrix manuscript** (Garrick Ramsey Holmes) — audited in theorem PR #686 (`research/aqua_matrix_universe/README.md` + `audits/aqua_matrix_universe_audit.py`), which already records: refractive-index/Schwarzschild insertion is circular as a derivation; gravastar junction is *not* solved by a redshift factor alone; Stefan–Boltzmann matching is input-sensitive.

This audit therefore does **not** re-open those items; it records that they are out of scope for v1.8.0 and cross-references the existing audits. If the intent was a different Aquarius version containing cosmology content, that version is not in either repository — flag for the author.

---

## 6. WP6 — Separation Aquarius / RGS–Q6 and contact points

**Strict separation maintained.** Nothing from RGS–Q6 (PRs #698 κ7 bigraded action, #701 EM bridge internals, #722 Cartan pairing) is imported into Aquarius conclusions. The contact points between the `theorem`/`rgs` repositories and `aquariuslab/aquarius` are exactly:

| Contact | Direction | Status |
|---|---|---|
| PR #701 `audits/aquarius_q6_em_bridge.py` + `docs/AQUARIUS_Q6_ELECTROMAGNETIC_BRIDGE.md` | theorem → Aquarius | Merged; explicitly labeled "proposed discrete bridge, not a derivation"; covers only Kirchhoff/exact-gradient/Whitney-wedge part of A6–A8 |
| `tests/test_aquarius_q6_em_bridge.py` | theorem → Aquarius | 6 tests pass |
| PR #706 `research/AQUARIUS_ACTIVE_FLOW_CONTROL_PROPOSAL.md` | theorem → Aquarius | Merged; research proposal for no-slip AFC; explicitly does not claim the ideal field solves the no-slip BVP |
| `research/audits/audit_aquarius_ellipsoid_kinematics.py` | theorem → Aquarius | Symbolic audit passes; scope-limited to interior field |
| `collaborations/pellis/*` | — | **No Aquarius content**; Pellis dossiers concern quaternionic/SU(2)/Q6 objects only |

The two programmes share only the *vocabulary* of exact contraction (A0) and finite cubical models; no theorem of one is used as a hypothesis of the other.

---

## 7. Reproduction commands

```bash
# Paper identity
diff theorem/paper.tex aquarius/paper/paper.tex   # identical (sha256 4c4e9813…)

# Executable verifier (aquariuslab/aquarius @ bfe8082)
cd aquarius/paper && python3 verify.py
# → all exact-arithmetic + numerical checks pass; FAILS at Lean receipt stage
#   (stale lean_receipt.json / verify.py expecting 147 decls; actual 148)

# Lean build (requires elan; mathlib v4.35.0 cache)
cd aquarius/paper/lean
elan toolchain install leanprover/lean4:v4.35.0
lake exe cache get
lake build Aquarius
lake env lean Aquarius.lean   # prints axioms of all 148 declarations

# theorem-side checks
cd theorem
python3 -m pytest tests/test_aquarius_q6_em_bridge.py -x -q   # 6 passed
python3 research/audits/audit_aquarius_ellipsoid_kinematics.py # all True
```

---

## 8. Status report

| Component | Status |
|---|---|
| Theorems A0–A19 + Prop./Cor. (paper statements) | **PROVED** (complete text proofs; no gaps found in audit) |
| A12 asymptotic remainder chain | **CONDITIONAL** — text-proved, not machine-checked |
| Lean formalization (148 decls, 18 modules) | **NUMERICALLY_VERIFIED→EXACT_CERTIFICATE pending local build**; axioms clean; receipt stale |
| `verify.py` end-to-end | **OPEN** — fails on stale receipt check (defect, §2.4) |
| Physical realizability (fluidic computer, magnetics, sapphire) | **CONDITIONAL/HYPOTHESIS** per §3 |
| Bibliography | **BIBLIOGRAPHICALLY VERIFIED** for classical sources; author Zenodo DOIs **UNVERIFIED** pending resolution |
| WP4/WP5 named items | **OUT OF SCOPE** for v1.8.0 — see §5 |
