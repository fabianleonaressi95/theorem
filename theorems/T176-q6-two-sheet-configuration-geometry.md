# T176 — Lie-Groupoid and Euler–Cartan Framework for the PSU–Anti-Twin Two-Sheet Geometry

Status: OPEN — PROGRAM / FRAMEWORK CARD. This is mathematical
scaffolding with declared generalizations, not a theorem asserting a
physical two-sheet solution. It reuses finite identities certified
elsewhere (T173, T174, T177); no wormhole solution, gravitational
dynamics, or physical PSU–Anti-Twin identification is claimed.

Primary structural reference: Izosimov–Khesin, *Vortex sheets and
diffeomorphism groupoids*, Adv. Math. 338 (2018) 447–501
(arXiv:1705.01603v2). Geodesic/Euler–Arnold background:
Arnold, Ann. Inst. Fourier 16 (1966) 319–361; Ebin–Marsden, Ann. of
Math. 92 (1970) 102–163; Holm–Marsden–Ratiu, Adv. Math. 137 (1998)
1–81. Cartan/junction background: Israel, Nuovo Cimento B 44
(1966) 1; Morris–Thorne, Am. J. Phys. 56 (1988) 395–412;
Mehdizadeh–Ziaie, Phys. Rev. D 95, 064049 (2017).
Full bibliography in `docs/research/psu_antitwin_literature_chain.md`.

## 1. What is borrowed, exactly

From Izosimov–Khesin (IK) we borrow the *pattern*, not the theorem:

- configuration object = a groupoid (not a group) of pairs of
  diffeomorphisms with a common interface;
- kinetic metric = sum of one-sided L2 metrics;
- dynamics = geodesic flow on that groupoid, giving bulk Euler
equations + an interface evolution equation;
- Hamiltonian structure on the dual of the Lie algebroid.

What we do NOT borrow: the specific IK groupoid is built for
incompressible Euler flow with a vortex sheet — velocity fields with
a *tangential* jump and continuous normal component
`u^+·n = u^-·n` on a moving surface Gamma. Whether the PSU–Anti-Twin
interface admits the same matching relation is obligation O1; it is
a modelling choice, not inherited.

## 2. Configuration space

Let `M = M_- ∪_Σ M_+` be a closed oriented 3-manifold split by an
embedded closed surface `Σ = ∂M_- = ∂M_+` (the throat candidate,
`ℓ = 0` in the two-sheet coordinates of the PSU–Anti-Twin
specification).

Candidate groupoid (to be defined precisely in O1):

    G_AT = { (η_-, η_+) ∈ Diff(M_-) × Diff(M_+) :
             η_-|_Σ and η_+|_Σ are compatible via a fixed
             identification ι : Σ → Σ }

Objects of the groupoid = interface configurations; arrows =
pairs of bulk diffeomorphisms respecting them. The compatibility
relation `~` on `Σ` must be specified: equality of pullbacks,
orientation-reversed identification, or a groupoid of *germs*
allowing a jump — each choice gives a different dynamics.

Regularity: function spaces must be declared (Ebin–Marsden
framework: Sobolev completions `H^s`, `s > 5/2` for 3D Euler).

## 3. Kinetic metric and common/relative split

Bulk kinetic energy (flat reference measures for the first
construction):

    E_bulk = 1/2 ∫_{M_-} |u_-|² dV_- + 1/2 ∫_{M_+} |u_+|² dV_+
           + E_Σ[u_-, u_+, Σ]

with `u^c = (u_+ + u_-)/2`, `u^r = (u_+ - u_-)/2`. When the two
sides carry the same measure and the interface term is absent or
symmetric,

    E_bulk = ∫_M (|u^c|² + |u^r|²) dV,

i.e. common and relative sectors decouple at the level of the
kinetic metric. Any coupling must come from `E_Σ` or from different
measures/metrics on the two sheets — this is the first place where
the two-sheet hypothesis becomes falsifiable (O2).

## 4. Euler–Arnold equations (formal)

On each sheet, geodesic motion of the right-invariant L2 metric gives
incompressible Euler:

    ∂_t u^± + ∇_{u^±} u^± = -∇p^±,   ∇·u^± = 0   on M_±,

plus the interface equation `∂_t Σ = #u` and pressure/jump
conditions at `Σ` derived from the groupoid variational principle
(IK §5–6). The precise form depends on the chosen matching
relation; for a vortex-sheet-type matching the normal component is
continuous while tangential velocity jumps, sourcing vorticity on
`Σ`.

Conservation targets to verify (O2): total energy, momentum map
associated with the residual symmetry group, and flux balance
across `Σ`.

## 5. Cartan data (added after dynamics, per obligation order)

Only after O1–O2 are settled do we introduce, independently on each
sheet:

    (e^±, ω^±),   e^± = e^c ± e^r,   ω^± = ω^c ± ω^r,
    T^± = de^± + ω^± ∧ e^±,
    R^± = dω^± + ω^± ∧ ω^±.

Critical warning (Tecchiolli 2019): `ω^±` must NOT be identified
with the Levi-Civita connection of `g^±` at the outset — that would
remove the torsion degree of freedom. In standard Einstein–Cartan
torsion is algebraically tied to spin density; propagating torsion
requires extra action terms.

Cross terms: `T^+ - T^-` is not simply the torsion of `e^r`; the
wedge products generate mixed `e^c–ω^r` / `e^r–ω^c` terms that must
be tracked explicitly.

## 6. Junction conditions at the throat

Israel (1966) junction conditions give the GR benchmark: continuity
of induced metric `h_ij`, and the jump `[K_ij]` of extrinsic
curvature sourcing a surface stress tensor `S_ij` — so induced-metric
continuity alone does NOT exclude a thin shell.

For a first-order (Palatini/Cartan) action the junction conditions
must be re-derived by varying the action, not imported from Israel
mechanically: `[e]`, `[ω]`, `[T]` may each carry independent jump
data. Morris–Thorne flare-out `b'(r_0) < 1` is a geometric
necessity condition for a traversable wormhole, not a stability
result. Mehdizadeh–Ziaie (Phys. Rev. D 95, 064049 (2017)) provides an existence
family with torsion + anisotropic fluid for comparison.

## 7. Bimetric caution (Hassan–Rosen / Hassan–Kocic 2018)

Two Lorentzian metrics `g^± = g^c ± g^r` cannot be chosen
arbitrarily: causal-cone compatibility is required for a well-posed
initial-value problem. Before any evolution is defined, verify:
`g^±` nondegenerate Lorentzian, and existence of a common time
function / compatible cones where a shared evolution is intended.
The Hassan–Rosen interaction potential is NOT assumed — our
interaction structure is a separate open question.

## 8. Discrete realization (Q6 side)

Finite anchors already certified:

- `M_0 = (A² + 20A + 114I)/72`, `L_0 = (−A² − 5A + 66I)/6` —
  polynomials in the H(6,2) adjacency (Bose–Mesner algebra),
  T173 exact certificate;
- seven vertex sectors `V_k`, `dim C(6,k)`, `μ_k = l_0(k)/m_0(k)`;
- antipodal intertwining `d_0 P_v = A_1 d_0`, grading `(−1)^k`,
  T173/T174;
- FEEC energy excess `G_n` sector-isotropic on full eigenspaces,
  T177.

Discretization warning: T173 uses the *stratified* `assemble_l2_masses`
convention, NOT the flat-cube `G^{⊗6}` Whitney convention — these
are different mass matrices (verified: `μ(k)=12k` vs the T173
table). Any two-sheet discrete model must declare its mass
convention explicitly.

## 9. Obligations (ordered work queue)

- **O1**: define `G_AT` precisely — objects, arrows, composition,
  source/target, interface relation `~`; prove groupoid axioms or
  find the obstruction. Deliverable: a definition + consistency
  checks, not a dynamics claim.
- **O2**: derive the two-sheet Euler equations from the groupoid
  Lagrangian; verify energy conservation, momentum maps, `Σ`-flux
  balance. Compare with IK equations in the matched limit.
- **O3**: Cartan extension — independent `(e^±, ω^±)`; derive
  torsion/curvature; identify which jumps are physical.
- **O4**: junction conditions from the first-order variational
  principle; check for thin-shell distributions; relate to Israel
  formula only as a benchmark.
- **O5**: Q6 discretization — operators preserving the
  Bose–Mesner sector decomposition; interface operators on the
  2-skeleton; test whether common/relative splitting commutes with
  `d_0`, `δ`, `P_v`, `A_1`.
- **O6**: only then — throat solution ansatz (`a(ℓ)=√(a_0²+ℓ²)`
  as starting guess), flare-out check, stability of sectors.
- **O7**: select (or rule out) one of the ten unoriented triple-flip partitions from [T178](T178-q6-discrete-chiral-grading-candidates.md) using the two-sheet/Vesica geometry; derive its action from the interface variational principle and construct an intertwiner to `C_RL=γ⁵⊗τ₃`. The discrete Q6 candidates alone do not identify physical chirality.
  Wormhole claims remain contingent on O1–O6; the chirality identification is an additional open obligation O7.

## 10. Epistemic status summary

| Layer | Status |
|---|---|
| IK groupoid Euler framework | PROVED in literature (incompressible, vortex sheet) |
| Arnold/Ebin–Marsden/HMR Euler–Arnold | PROVED in literature |
| Cartan coframe/connection, Israel junctions | PROVED in literature (GR/EC hypotheses) |
| Two Lorentzian sheets + interaction | OPEN — causal compatibility first |
| PSU–Anti-Twin identification | OPEN — requires O1–O6 |
| Wormhole/mass/gauge-sector claims | OPEN — not implied by this card |
