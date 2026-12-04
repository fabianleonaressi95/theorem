# Q6–D5 rank-124 fibre sum — certification feasibility (issue #764, WP-B)

**Baseline:** `main` @ `1e1ffa37`. Modules audited:
`src/rgs_q6_d5_integer_fiber_quotient.py`,
`rgs_q6_d5_saturated_kernel_bounds.py`,
`rgs_q6_d5_fiber_bessel_majorant.py`,
`rgs_q6_d5_gaussian_poisson.py`, `rgs_q6_d5_schur_bessel_bridge.py`.
All exact-arithmetic claims below were re-verified: quotient rank 5,
kernel rank 124, saturated SNF/HNF basis, unimodular splitting —
`reports/q6_d5_integer_fiber_quotient_2026-12-04.json` (`all_checks_passed`).

## 1. What is already certified (do not redo)

- Rational top eigenspace `ker(D1ᵀD1−12I)` dim 5 over Q; mode map
  `Π: Z^129→Q^5` rank 5; kernel `K_Z` rank 124 saturated (SNF + HNF).
- Unimodular splitting `Z^129 = Q_comp ⊕ K_Z` (det ±1, exact inverse).
- Wilson weight `∏ I_|n_e|(β)/I_0(β)` does NOT descend to quotient —
  strict non-invariance witnessed exactly.
- Convergence of the full fibre sum: PROVED analytically
  (`I_m/I_0 ≤ (β/2)^m/m!` + injective cycle map).
- Certified **upper bound** on the complete sum:
  `q6_d5_fiber_bessel_majorant` — convergent majorant, finite log-bound
  (≈555 at β=2 per prior report), labelled
  `ANALYTIC_CONVERGENT_MAJORANT_NOT_FULL_FIBER_EVALUATION`. Honest.
- Certified **tail bound** `q6_d5_certified_fiber_tail_bound` on omitted
  mass beyond edge-L1 cutoff — finite but astronomically loose.
- Poisson/Gaussian machinery works on rank ≤ ~6 slices with exact Gram
  matrices and float64 tail envelopes (not directed rounding).

## 2. Complexity of certified enumeration — quantitative, not rhetorical

Fibre = rank-124 lattice `Λ ⊂ Z^192` (edge-flux space), weight
`w(n) = ∏_e I_|n_e|(β)/I_0(β) ≤ (96β)^N/N!` with `N=‖n‖₁`.

**Volume argument (exact):** the number of lattice points of `Λ` in an
ellipsoid `{xᵀGx ≤ R²}` is ≈ `V_124·R^124/√det G` with
`log10 V_124 = −54.675`. Hence even for `R ~ 10` the count is
`~10^(124·log10 R − 54.7 − ½log10 detG)` — for moderate `det G` this
exceeds `10^60`. **Enumeration inside ANY useful cutoff is
computationally impossible**; this is now a quantitative statement, not
a "doubly exponential" slogan. Branch-and-bound cannot help: the weight
is log-concave-ish but the lattice has no product structure in the
kernel basis, so no factorization prunes 124 dimensions.

**What finite enumeration CAN do:** slices of rank r ≤ ~8–10 via the
existing `gaussian_poisson`/`schur_bessel_bridge` machinery (Gram exact,
tail envelopes float64). Each slice is a certified *partial* computation,
not a bound on the remainder unless paired with §3.

## 3. The real obstruction: the tail bound is finite but useless

`q6_d5_certified_fiber_tail_bound` majorizes shell `s` by
`2^192·C(s+191,191)·(96β)^s·192^s/s!`-type bounds. At β=2 the log-bound
is O(10²–10³) — i.e. the certified interval `[partial, partial+tail]`
has width `≫` any plausible value of the sum. **The obstruction is not
convergence (proved) but majorant sharpness.**

Two routes to a sharp bound:

- **(a) Bessel-factorial refinement:** the current bound replaces
  `∏|n_e|!` by `N!/192^N` (multinomial worst case). The true weight is
  much smaller on typical kernel vectors because the kernel basis is
  sparse (HNF rows have small support). A support-aware majorant —
  group edges by HNF support blocks — could gain orders of magnitude.
  Feasibility: needs the actual Gram/sparsity pattern; moderate work,
  uncertain gain.
- **(b) Poisson on the dual fibre lattice:** `θ_Λ(t) = t^{-62}/√detG ·
  θ_{Λ*}(1/t)`. The Wilson weight is NOT Gaussian, but at large β the
  Bessel ratio has a convergent expansion; a Poisson-resummed tail could
  convert the 124-dim primal sum into a dual sum dominated by few short
  dual vectors **if** the weight admits a theta-like integral
  representation. `I_m(β)/I_0(β)` does have such representations
  (character expansions), but deriving a *uniform* majorant on the dual
  side is the same analytical difficulty transposed — OPEN, not merely
  computational.

## 4. Certified interval — honest status

**Cannot be produced with current inputs.** What CAN be delivered now:

1. A declared finite-rank slice sum with exact Gram + float64 tail
   envelopes (existing machinery, extend to rank ~8).
2. The analytic majorant bound (existing, valid for all β>0).
3. A *conditional* interval `[S_slice, S_slice + tail_bound]` —
   certified but uselessly wide; must be labelled as such.

**Reformulated acceptance (proposal for maintainer):** replace
"certified interval for the complete sum" by
"certified partial sums on declared slices + rigorous remainder bound,
with the remainder bound's width reported honestly". The full-sum
certification is a research problem (sharp 124-dim lattice majorant or
Poisson duality), not an engineering task.

## 5. Gaussian/Schur comparison — what is quantified

- `schur_bessel_bridge`: pointwise Bessel-vs-Gaussian errors on finite
  cubes — exact weights, approximation labelled.
- `gaussian_poisson`: primal/dual theta enclosures overlap on rank-3
  slices — validates the *machinery*, not the full sum.
- **Missing for WP-B.4:** a bound on `|w_Bessel − w_Gauss|` summed over
  the fibre — requires the same tail control as §3. No uniform
  Gaussian approximation at finite β is claimed anywhere; correct.

## 6. Complexity summary for the issue

| task | cost | verdict |
|---|---|---|
| exact SNF/splitting/quotient | done, seconds–minutes | PROVED |
| full fibre enumeration | `~10^60+` points at useful cutoff | IMPOSSIBLE |
| sharp tail majorant | open analysis problem | OPEN |
| Poisson dual route | needs uniform dual bound | OPEN |
| certified interval now | width ≫ sum | NOT USEFUL, must be labelled |
| rank ≤8 slice certificates | feasible today | DELIVERABLE |

## 7. Recommendation

Keep #84 open with scope reduced to: "certified slice sums + honest
remainder bounds + documented obstruction to full certification".
The deliverable PR for this WP adds: this analysis + (optional) an
extended rank-6/8 slice run with the existing exact machinery. No claim
of Hua/Bergman/QCD/3+1D physics is made or implied.
