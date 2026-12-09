# Aquarius v1.8.0 — Open Problems Register

Ranked by impact on the paper's claims. Dependencies and acceptance criteria are stated so each item is independently closable. Companion document: `AQUARIUS_V1_8_INDEPENDENT_AUDIT.md`.

## P0 — Reproducibility (blocks the "machine-checked" claim as shipped)

### OP-1. Stale Lean receipt and verifier
- **Problem:** `paper/evidence/lean_receipt.json` records 147 axiom-checked declarations and pre-`4c56f6b` SHA-256 hashes for 4 of 18 modules; `verify.py` hard-codes 147 and therefore fails on current main (`bfe8082`) after all math checks pass.
- **Fix:** regenerate the receipt (`lake env lean Aquarius.lean` output → `lean_receipt.json` + `lean_axioms.txt`) and update `verify.py` to 148 (or read the count from the receipt).
- **Acceptance:** `python3 verify.py` exits 0 on a clean checkout; receipt hashes match `sha256sum` of all 18 files.
- **Depends on:** a successful local `lake build Aquarius` (OP-2).

### OP-2. Independent Lean rebuild
- **Problem:** the 148-declaration claim rests on author-generated receipts; no CI job builds the Lean project (repo CI runs node tests + `proofs/swap_check.py` only).
- **Fix:** publish a CI workflow or documented `lake build` log; ideally a `lake exe cache get && lake build Aquarius` run by a second party.
- **Acceptance:** clean-environment `lake build Aquarius` succeeds with mathlib `v4.35.0`; `#print axioms` output matches `lean_axioms.txt` byte-for-byte modulo formatting.
- **Status at audit time:** toolchain installed; mathlib cache fetch in progress — see audit §7.

## P1 — Mathematical gaps

### OP-3. A12(a) asymptotic chain not machine-checked
- **Problem:** the $O(\alpha^7)$ uniform remainder bounds connecting the true Poincaré return map $W_{E,\ell}$ to the defined `nonAffineAngle`/`connectedTripleDeriv` are proved only in the paper text (proof sketch spanning ~1 page of estimates).
- **Strategy:** either (a) formalize the Gronwall/majorant argument in Lean, or (b) supply a self-contained analytic appendix with all remainder estimates made explicit, plus an independent numerical check of the $\alpha^6$ coefficient against direct ODE integration of \eqref{eq:arc_ode}.
- **Acceptance:** a reader can verify each $O(\cdot)$ bound without trusting the sketch; numerical coefficient match to $<10^{-10}$ on at least one $(j,g)\in\mathcal M_{\rm rec}$.

### OP-4. Prop. ternary(b) Markov-channel law
- **Problem:** $M_{\rm unify(x)}M_{\rm unify(y)}=M_{\rm unify(unify(x,y))}$ depends on the definition of $M_x$ in the external `unifier` paper; the statement is not self-contained.
- **Acceptance:** restate $M_x$ explicitly in the paper or cite the exact definition with a proof sketch.

## P2 — Physical validity

### OP-5. Constitutive derivation of the Kelvin-force model
- **Problem:** A6–A8 assume a linear-susceptibility Kelvin force $\frac{\chi_m}{2\mu_0}\nabla|\bB|^2$; no derivation from Maxwell stress or magnetization is given, and validity ranges (field strength, susceptibility magnitude, temperature dependence) are unstated.
- **Strategy:** cite a standard ferrohydrodynamics reference for the force law's regime; estimate $\chi_m$ for the working fluid (e.g., water $\chi_m\approx-9\times10^{-6}$, MnCl₂ solutions) and the resulting pressure bias $\Delta P_B$ in laboratory units.
- **Acceptance:** a table mapping $(B,j_e,\chi_m)\to\Delta P_B$ in Pa for a concrete fluid, compared against the junction's $\Delta P$ scale.

### OP-6. Junction linear-response assumption
- **Problem:** A10's trit levels require three equal *linear* conductances; real microfluidic junctions are nonlinear.
- **Strategy:** the author's `prototype/sim/triodos_lbm.py` 3D results (~0.7% $\Delta P$ settling) should be documented in the paper or a companion note with mesh, Re, and convergence data.
- **Acceptance:** published LBM parameters + grid-convergence statement, or an explicit "model assumption" label in Theorem A10's statement.

### OP-7. Modal tuning tolerances
- **Problem:** A14(d)/A15–A17 require exact frequency ratios ($\Omega_d/\Omega_s=3/2$, $\varepsilon=5/8,4$, $h\Omega_\pm T\in\pi\mathbb Z$). Sensitivity to detuning $\delta\omega$ is not quantified.
- **Strategy:** first-order perturbation of the swap fidelity vs. detuning; relate to achievable $Q$ in the proposed vessels.
- **Acceptance:** formula or table of fidelity loss per fractional detuning.

### OP-8. Dissipation budget vs. Landauer claim
- **Problem:** Corollary `nested_erasure` bounds *mandatory* erasure at the boundary but does not compute actual dissipation (viscous, switching, control). The paper is careful here, but a reader may over-read "zero switching work" as "zero dissipation".
- **Acceptance:** an explicit statement (already partially present) plus, ideally, an order-of-magnitude viscous dissipation estimate for a benchmark vessel from the prototype CAD parameters.

## P3 — Scope clarification

### OP-9. WP4/WP5 named items are absent from v1.8.0
- **Problem:** collision table, index/metric from molecular dynamics, CMB robustness, observational thresholds, gravastar/Israel junction — none occur in this paper or repo.
- **Resolution needed from author:** confirm these belong to other manuscripts (spectral-collision papers; Aqua-Matrix/PR #686 audit) or supply the version containing them.
- **Acceptance:** a pointer to the correct document, or removal of the items from the audit scope.

### OP-10. Bibliography DOI verification
- **Problem:** 16 author Zenodo DOIs + release DOI `10.5281/zenodo.24756098` unverifiable from the audit network (HTTP 403).
- **Acceptance:** each DOI resolves to a record whose title/version matches the bibitem.

## Suggested next steps (ordered)

1. Regenerate `lean_receipt.json` + `verify.py` count → OP-1 (small, unblocks trust).
2. Attempt/obtain independent `lake build` → OP-2.
3. Publish A12(a) estimates appendix or Lean formalization → OP-3.
4. Add constitutive/tolerance tables for the physical model → OP-5, OP-6, OP-7.
5. Clarify scope of cosmology items → OP-9.
