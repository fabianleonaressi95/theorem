# Haramein–Rauscher "The Origin of Spin" (2005): equation-by-equation reconstruction audit

Source: `the-origin-of-spin-consideration-of-torque-and-coriolis-16jr7v34ep.pdf`
(versioned on `main`). Equation numbers refer to the paper's own numbering
(extracted via `pdftotext`; some formulas are OCR-degraded and are flagged).

Statuses: **[PAPER]** = claim as printed; **[RECON]** = our reconstruction;
**[CHECK]** = independent verification; **[REFUTED]** = demonstrably false
as stated; **[OPEN]** = cannot be decided without more structure.

## 1. Mechanical precursor (eqs. 11–14)

- **[PAPER]** Torsion of a shaft: `β = π M r⁴ Θ / (2d)`; torque `τ = βΘ`.
- **[PAPER]** Rank-2 "torque tensor" inserted into the stress-energy tensor:
  `τ_μν = π W r⁴ Θ_μν / (2R)`, `W` a "generalized modulus", `R` a curvature
  path length in U⁴, `Θ_μν` a rotation tensor.
- **[CHECK]** Dimensional analysis: `β` has units of torque (energy); `τ_μν`
  as a component of `T_μν` must have units of energy density (energy/volume
  in c=G=1, or stress). The map "shaft torque → stress-energy component"
  is **asserted, not derived**: no volume/area normalization, no
  `√−g`, no derivative structure connects eq. (14) to a tensor density.
  **[OPEN/OBSTRUCTED]** — this is the first gap: the insertion is
  phenomenological, not variational.

## 2. Field equations (eqs. 20–29)

- **[PAPER]** Variational principle `δ∫ −η(R + L) d⁴x = 0` (eq. 20), `η_μν`
  the U⁴ metric, `R` "subtended curvature density".
- **[PAPER]** "Field equations" (eq. 21, OCR-degraded):
  `−η_μν + ∇_σ τ_μν^σ + 2 τ_σβμ τ_μσβ = 0` — a rank-2 equation built from
  the rank-3 torsion `τ^σ_μν` and its divergence, **not** the Einstein
  tensor `G_μν = R_μν − ½Rg_μν`. No `R_μν` term appears.
- **[RECON]** Eq. (21) resembles a *torsion-only* field equation —
  structurally closer to a teleparallel/Weitzenböck-type equation
  (`∇T + T·T` algebraic in torsion) than to Einstein's equation. If
  curvature `R` is set to zero (absolute parallelism), this is the
  natural field equation of a teleparallel theory. **[CANDIDATE]** —
  the closest standard framework is TEGR/teleparallel gravity, not ECSK.
- **[PAPER]** Source split (eqs. 22–25): `J_μν = κT_μν − Kj_μν/2`,
  `j_μν` an antisymmetric "spin" source; gauge invariance condition
  `∫ η τ_μν λ^μν = 0` for arbitrary `λ_μν`.
- **[PAPER]** Torsion sourced algebraically (eq. 26, OCR-degraded):
  `τ^σ_;μν ∝ τ_μν αβ j^σ_αβ` — torsion proportional to a *product* of
  torsion and spin current.
- **[CHECK] vs ECSK/Cartan**: standard Einstein–Cartan gives the *linear*
  algebraic Cartan equation
  `T^ρ_μν = κ (s^ρ_μν − δ^ρ_μ s_αν^α + δ^ρ_ν s_αμ^α)` sourced by the
  spin current `s^{μνρ}` — no quadratic `τ·j` coupling. Haramein's eq.
  (26) is structurally different: torsion appears on both sides
  (implicit/nonlinear). Whether it reduces to Cartan in some limit is
  **[OPEN]** — the OCR damage prevents a definitive reading; the
  preprint equations should be checked against a cleaner source.
- **[PAPER]** Total stress-energy (eq. 28): `T^v_μν = KΤ_μν + κτ_μν`
  — matter term plus rank-2 torque term added *inside* `T_μν`.
- **[CHECK]** Conservation: `∂_ν T^μν = 0` is asserted for the first
  term only. For the nonsymmetric total `T`, conservation requires
  `∇_ν T^{μν} + ∇_ν τ^{μν} + (torsion couplings) = 0`-type identities
  from the Bianchi identities of the full connection. The paper does
  not derive this; **[OPEN]** whether eqs. (21)+(28) imply a conserved
  total current.
- **[PAPER]** Modified Einstein equation (eq. 29, OCR-degraded):
  `R_μν − ½Rη_μν − Λη_μν = KΤ_μν + κτ_μν` — standard Einstein tensor
  on the left, but now sourced by *both* matter and the rank-2 torque
  tensor `τ_μν` directly (not through spin current).
- **[CHECK]** This is the cleanest statement of the proposal: torque
  enters as a *direct source of curvature*, alongside `T_μν`. This is
  **not** Einstein–Cartan (where torsion is sourced by spin and does
  not directly curve in the minimal theory — the `T²` corrections are
  second-order). Direct `τ_μν → G_μν` coupling is a *different*
  theory; consistency requires the τ-torsion sector to satisfy its
  own Bianchi identity. **[OPEN]** — a legitimate research direction,
  not a refutation, but unproven.

## 2b. Critical group-theory point

- **[PAPER]** `U4 = U1 × U1 × U1 × U1` "represents the dual torus
  structure"; used as the spacetime group.
- **[REFUTED-as-stated]** `U(4)` is a 16-dimensional compact Lie group;
  `U(1)^4 ≅ T⁴` is its *maximal torus* (4-dimensional), not the group
  itself. The paper's identification conflates a group with its maximal
  torus. If the intended object is `T⁴` (or `U(1)^4` gauge structure),
  the notation must be corrected; the "domain of action of torque"
  claim then refers to a torus, whose topology (no hairs, absolute
  parallelism admissible) is at least *consistent* with their
  topological argument — **[CHECK]** the covering/holonomy structure
  would need explicit maps.
- **[CHECK]** "24 elements of the torsion tensor": `T^ρ_μν` antisymmetric
  in `(μν)` has `4·C(4,2) = 24` components — count is correct. Their
  claimed relation to "24 elements" (of the cuboctahedron/cube
  symmetry group S4, order 24) is a *numerical coincidence at group
  level* — same caveat as our W(D₃)≅S₄ analysis: isomorphism of abstract
  groups does not identify actions. **[OPEN]**

## 3. Links to the theorem program (explicit, falsifiable)

| Paper object | theorem-side object | status |
|---|---|---|
| torsion `T^ρ_μν`, 24 components | Q6 Hodge-1 coexact sector / Cartan torsion 2-form `T^i` on the 2-skeleton | **[OPEN]** — need a map; our torsion work (#400) shows `T^i_ab` couples to polarization, not automatically to mechanical torque |
| affine connection `Γ` unsymmetric | Ehresmann/Spin connection on Q6 panel bundle (PR #766) | **[OPEN]** — different connection types (affine vs principal) |
| `U(1)^4` torus | Q6 gauge group / maximal torus of SU(4)? | **[CANDIDATE]** — SU(4) has rank 3, maximal torus T³ not T⁴; U(4) maximal torus T⁴ ✓ if they mean U(4) |
| absolute parallelism | flat/teleparallel sector of Cartan analysis | **[CANDIDATE]** — teleparallel gravity is the honest standard frame |
| Kerr–Newman modified metric | — | **[OPEN]** — no theorem-side counterpart yet |
| torque↔torsion↔spin chain | our no-go results: linear `T·B_⊥` cannot source torsion (PR #774/#770) | **[RELEVANT]** — independent confirmation that naive torsion sourcing fails; Haramein's nonlinear `τ·j` coupling is precisely the kind of term our analysis didn't cover |

## 4. What would falsify / verify

1. **Bianchi/conservation check**: derive `∇_ν (KΤ^{μν} + κτ^{μν}) = 0`
   from eqs. (21)+(29) — if it fails, the theory is inconsistent as stated.
2. **Cartan limit**: does eq. (26) reduce to the ECSK Cartan equation when
   `τ` is small? Requires the clean equation text.
3. **Teleparallel reading**: if eq. (21) is curvature-free, compare
   directly with TEGR field equations — a concrete, checkable
   correspondence.
4. **U(1)^4 → T⁴ correction** and explicit maps to S³≅SU(2)/S⁴ claims.
5. **The `τ_μν` → `G_μν` direct coupling**: derive the effective
   `g_eff` — connects to our `K_Q6` program only if a kinetic term for
   `τ` emerges.

## 5. Honest bottom line

The paper's core move — inserting a mechanical torque tensor into
`T_μν` and letting torsion curve spacetime directly — is a *legitimate
research hypothesis* that does NOT follow from Einstein–Cartan. Its
weakest points: (a) the rank-2 `τ_μν` is never derived from a Lagrangian
variation (eq. 14→28 is asserted); (b) conservation/Bianchi consistency
is unverified; (c) `U4 = U(1)^4` is group-theoretically incorrect as
stated; (d) eq. (21) is not the Einstein equation and needs the
teleparallel interpretation to make sense. The strongest lead for a
rigorous bridge is the **teleparallel/Weitzenböck reading** — the
paper's own "absolute parallelism" language points there.
