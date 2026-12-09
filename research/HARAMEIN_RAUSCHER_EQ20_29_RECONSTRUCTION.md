# Haramein–Rauscher eqs. (20)–(29): full reconstruction attempt + Bianchi/conservation check

Source: same PDF as `HARAMEIN_RAUSCHER_TORSION_RECONSTRUCTION.md`; clean
`pdftotext -layout` transcription of printed pp. 158–159. Cross-checked
against the independent dimensional audit on PR #860
(`audits/haramein_equations_14_38_44_dimensional_audit.md`, image-level
transcription of eqs. 14, 38–44).

Statuses: **[T]** transcribed from text layer; **[IMG]** verified only
against PR #860's page-image transcription; **[RECON]** our reconstruction;
**[CHECK]** independent check; **[OPEN]** undecidable from available text.

## 1. Clean transcription (eqs. 20–29)

```
(20)  δ ∫ −η(R + L) d⁴x = 0                    [T]
(21)  −η_μν + ∇_σ τ_μν^σ + 2 τ_σβμ τ_μσβ = 0   [T, index-scrambled]
(22)  δ ∫ (R_ρ + κL_ρ + K L_α) d⁴x = 0        [T]
(23a) δL_ρ = Τ_ρμν δg^μν ;  (23b) δL_α = j_αμν δψ^μν   [T]
(24)  J_μν = κΤ_μν − Kj_μν/2                  [T]
(25)  η_μν − 2τ_αβ^{μν} τ ... = J_μν           [T, severely garbled]
(26)  τ^σ_;μν,σ = (3K/sκ) τ_μν^{αβ} j_αβ^σ    [T, index order ambiguous]
(27)  ds² = e^{2ν}dt² − e^{2λ}dr² − r²dΩ + ... [T]
(28)  T^v_μν = KΤ_μν + κτ_μν                   [T]
(29)  R_μν − ½R η_μν − Λη_μν = KT_μν + κτ_μν  [T]
```

Text-layer statements: `η_μν` = "g_μν expressed in U4 space";
`Τ_μν` = density stress-energy; `τ` = "antisymmetric derivative of a
second-rank potential field ψ_μν^σ" (i.e. **torsion is treated as a field
strength of a rank-2 potential**, analogous to `F = dA`); `κ = 8π`, `K`
torque coupling; c = G = 1 in this section.

## 2. Structural reconstruction — the two-equation reading

The only internally consistent reading of (21)+(29) is a **metric-affine
split**:

- **Eq. (29)** = metric field equation: Levi-Civita Einstein tensor of
  `η` sourced by matter `Τ` **plus** rank-2 torque `τ` directly.
- **Eq. (21)** = connection/torsion sector equation: a rank-2 equation
  built only from `τ` (rank-3 torsion), its divergence, and a quadratic
  torsion term — no curvature, no sources.

**[RECON] Teleparallel candidate**: the operator structure
`∇_σ T_μν^σ + T·T` in (21) is exactly the component form of a
curvature-like object `R(Γ) = dΓ + Γ∧Γ` for a torsion-carrying
connection. If (21) is the statement **R(Γ_U4) = 0** (absolute
parallelism — which the paper explicitly claims: "absolute parallelism
is maintained"), then the U4 connection is *flat with torsion* —
i.e. a **Weitzenböck/teleparallel** geometry. This is the strongest
standard-framework candidate for the whole construction, stronger than
the ECSK reading, because:
- ECSK keeps Levi-Civita curvature and adds algebraic torsion;
- here the paper claims BOTH "torsion as geometry" AND (eq. 29)
  curvature sourced by τ — which is only consistent if the curvature
  in (29) is the *Levi-Civita* curvature of `η` while the connection is
  independently torsionful (metric-affine), OR if (21) is a constraint
  not a flatness condition.

**[OPEN]** The two readings are mutually exclusive and cannot be
decided from the text layer: (a) teleparallel — curvature ≡ 0, then
(29)'s `R_μν` must be Levi-Civita-of-η (fine, standard Palatini split);
(b) metric-affine — (21) is an independent torsion dynamics equation.
Both reduce to GR+torsion in the τ→0 limit only if the quadratic
`T·T` term is the contortion² contribution to the Einstein tensor —
which is the standard metric-affine identity.

## 3. Bianchi / conservation check — the decisive test

Take `∇^μ` of eq. (29). Since `G_μν(η)` obeys the contracted Bianchi
identity `∇^μG_μν = 0` and `∇^μg_μν = 0`, consistency REQUIRES

```
K ∇^μ Τ_μν + κ ∇^μ τ_μν = 0        (C)
```

- **[PAPER]** asserts `∂_ν T^μν = 0` for the first term of (28) only.
- **[CHECK]** `τ_μν` is NOT a Noether current of the stated action
  (20)/(22): it is defined by the algebraic-mechanical formula (14),
  not by `δS/δ(something)`. Nothing in (20)–(26) yields `∇^μτ_μν = 0`
  as an identity.
- **[RECON]** If `τ_μν` is sourced by the torsion sector via (26), then
  (C) can only hold if eq. (21) implies `∇^μτ_μν = 0` — but (21) is a
  *field equation for τ itself* (sets `∇T + T·T = 0`), not a
  conservation law. A field equation and a conservation law are
  different objects; equating them is precisely the gap.
- **[CHECK] vs Maxwell analogy**: the paper's own structure treats
  torsion like a gauge field strength (`τ = dψ`, "antisymmetric
  derivative of ψ_μν^σ"). For `F = dA`, `∇·F = J` — the divergence is
  sourced, NOT zero. If `τ` behaves like `F`, then (C) requires
  `∇^μτ_μν = J_μν`-type source — which would have to come from eq.
  (24)/(25). Eq. (25) is too garbled to verify this. **[OPEN→likely
  gap]**: under the gauge-field reading, `∇^μτ_μν ≠ 0` generically,
  so (29) is consistent ONLY IF a compensating source equation exists
  — the paper does not exhibit one.

**Verdict on (C)**: conservation is **not derivable** from eqs.
(20)–(29) as transcribed. Either (i) τ_μν must be shown covariantly
conserved (no mechanism given), or (ii) the τ source in (29) must be
replaced by a conserved current built from τ and its potential ψ.
This is a concrete, checkable obstruction — not a proof of
inconsistency, because (25)/(26) are too OCR-damaged to exclude a
hidden identity.

## 4. Dimensional audit (incorporating PR #860's image-level result)

PR #860 transcribed eqs. (38)–(44) from page images and found:

- Eq. (38): `T^μν = (8πc⁴/G)Τ^μν + (8πG/c⁴)·ℓ·τ^μν` — the coefficient
  on `Τ` is `c⁴/G = F` (force), the **reciprocal** of the standard
  Einstein coupling `G/c⁴`. Same reciprocal in (44).
- Eq. (44) LHS claimed "units cm²"; standard `R_μν − ½Rg_μν` has
  units cm⁻² (for length coordinates, dimensionless metric).
- With `[τ] = FL` (torque), `[ℓ] = L`, the τ-term coefficient gives
  `(G/c⁴)·ℓ·τ ~ L²`, not `L⁻²`.

**[CHECK] → conditional REFUTED-as-printed**: under the paper's own
stated dimensions (τ = torque, T = energy density, R = curvature),
eq. (44) is dimensionally inconsistent — the reciprocal `c⁴/G` vs
`G/c⁴` cannot be a typo for BOTH terms (it appears in (38), (43) and
(44) consistently), suggesting either a nonstandard source
normalization that is never defined, or an error carried through the
Planck-rescaling algebra (38)→(44). Per #860's decision gate: do NOT
silently fix the reciprocal and claim to reproduce the 2005 model.

Note: eqs. (20)–(29) are stated in `c = G = 1` units, so this
dimensional objection applies specifically to the (38)–(44)
rescaling section — it does NOT by itself invalidate (29), but it
means (29) and (44) cannot be the same equation under consistent
units, which is itself an internal inconsistency of the paper.

## 5. What remains genuinely open (ranked by decidability)

1. **Clean transcription of (25) and (26)** — the two most garbled
   equations carry the source/consistency structure. Requires page
   images (pp. 158–159) transcribed independently; pdftotext is
   insufficient.
2. **Definition of `τ_μν` as a tensor**: transformation law, symmetry,
   and the map from mechanical torque (14) to a tensor density are
   absent. Eq. (14) yields torque dimensions `FL`, not energy-density
   `FL⁻²` — the conversion factor (divide by a 3-volume? `√−g`? a
   fixed 4-volume?) is never specified.
3. **Teleparallel vs metric-affine reading** of (21) — decidable once
   (25)/(26) are clean.
4. **The `ψ_μν^σ` potential**: if torsion `τ = dψ` with ψ a rank-2
   potential, the gauge group and Bianchi identity for ψ are
   unspecified; compare with 2-form gauge potentials (Kalb–Ramond
   type) — a `ψ_{μν}` potential with `τ_{μνσ} = ∇_[μ ψ_ν]σ`-type
   definition would make torsion a *gauge field strength*, which is a
   concrete alternative to ECSK.
5. **Conservation identity**: must be derived from the complete
   action (22) — which itself is not fully specified (the `L_α`
   torque Lagrangian is never written down).

## 6. Links to theorem-side machinery (unchanged, now sharper)

- The "torsion = field strength of a rank-2 potential" reading maps
  naturally onto a **discrete 2-form / face-cochain** on the cubical
  complex — the same `d` we already use (`T = dψ` is literally a
  coboundary). If ψ lives on faces (240 of them on Q6's 2-skeleton),
  `τ` lives on 3-cells — but Q6's 2-skeleton has NO 3-cells, so the
  discrete analog requires the full cubical complex
  (`grid_complex` levels) not the 2-skeleton. **Concrete next
  computation**: build `T = dψ` on `grid_complex(1)` (4860 faces →
  3-cells) and test whether the quadratic `T·T` structure of (21)
  reproduces the contortion² terms of the metric-affine Einstein
  tensor on a flat cubical background.
- The conservation obstruction (C) is exactly the kind of identity
  our Noether/current audits already test — reusable machinery.
