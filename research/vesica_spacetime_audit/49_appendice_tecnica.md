# Technical appendix — material displaced from the 50-minute talk

Backup slides / handout content for `47_talk_script_50min.md`.
Nothing here is spoken in the main version; everything here is
already certified or labelled in the research notes.

## A. Cubical structure of Q6 (for slide 8 backup)

The 64-state product carries a cubical cell structure used by the
FEEC/Hodge audits:

- 64 vertices (the states), 192 edges, 240 square 2-cells;
- boundary maps satisfy `B₁B₂ = 0` — the discrete `∂∘∂ = 0`;
- ranks: `rank B₁ = 63`, `rank B₂ = 129` on the filled 2-skeleton;
- the edge-qubit CSS pair `(B₁, B₂ᵀ)` has `k = 0` logical qubits —
  a statement about *that* qubit placement only, not a no-go for
  topological sectors in the Q6/esagram construction
  (`Q6_LOGICAL_SECTORS_ESAGRAMS_BETTI_CLARIFICATION.md`).

FEEC convergence statements are `CONDITIONAL` on the chosen
connection and mesh hypotheses; the natural symmetry group of the
Q6 complex is `OPEN`, and the 7-dimensional permutation module is
reducible — do not call the 7 irreducible (note 46 §2B).

## B. The 49-refinement under GL(3,2)×GL(3,2)

Under the *chosen* action of `GL(3,2) × GL(3,2)` on
`V₇ ⊗ V₇`, the mixed block refines as `49 = 1 + 6 + 6 + 36`.
This is `CONDITIONAL` on the group action: the natural symmetry
group of Q6 itself is `OPEN`. State the action before stating
the refinement; never present 49→(1+6+6+36) as unconditional.

## C. Vesica / Eisenstein arithmetic (parallel branch)

- Vesica chord: `L = 2√(R² − d²/4)`; at `d = R`, `L = √3·R` —
  `EXACT`.
- Sphere intersection: circle of radius `r = √(R² − d²/4)` in the
  radical plane — `EXACT`.
- Eisenstein-integer norm computation: `EXACT` arithmetic
  observation; it does **not** generate a Penrose tiling, a
  cut-and-project window, or a map to Q6 (note 46 §2C, §6).
- The generic binocular triangle is not a Vesica: for eccentric
  target `X ≠ 0`, `r_L ≠ r_R` (PR #1399, `EXACT`).
- **Binary completion (PR #1427, nota 50)**: alternative to the
  prohibited direct generation — the vesica supplies metric
  support; three binary coordinates per channel generate
  T=F₂³; PG(2,2) and Q6=T×T follow algebraically
  (`EXACT_CERTIFICATE`). Screened 8 candidates for the third bit:
  only `C1_sphere = 1{|P−E_E|≤R}`, `R=|F−E_E|`, is canonical
  (no threshold) and genuinely eye-specific (analytic witnesses);
  `C6_band` survives but is threshold-conditional; shared
  (δ, Panum, horopter, depth) and complementary (dev-from-
  cyclopean, closer-eye) candidates carry one binocular degree of
  freedom and collapse the product to ≤32 states. Joint audit:
  only 12–20 of 64 (T_L,T_R) pairs realized on the
  near-fixation grid — `NUMERIC`; full coverage OPEN.

## D. Vieth–Müller / Panum audit parameters

From `13_architettura_vieth_muller.md` / `BINOCULAR_VIETH_MULLER_BRIDGE`:

- Convergence angle `θ = 2 arctan(b/2D)`: `EXACT` (error ~4e-16).
- Zero-disparity locus = front arc of the circle through
  `E_L, E_R, F` (the Vieth–Müller horopter): `|δ| < 2.2e-16` on the
  audited front arc; the rear arc is degenerate and excluded.
- Panum tolerance used in audits: `|δ| ≤ 0.02 rad` — a numerical
  band around the horopter, **not** a universal physiological
  constant; `NUMERIC`/audit parameter.
- Triangulation `(α_L, α_R) → P`: exact, max error ~3e-14.
- Fusion weights `w_L + w_R = 1`: convex-combination model;
  physiological weights `OPEN-ESPERIMENT`.

## E. Zernike–Hodge certificates (#1417–#1419)

- Weighted Gram on stereographic hemisphere: entries in
  `ℚ + ℚ·log 2` — `EXACT_CERTIFICATE`.
- Galerkin stiffness: rational entries via `Fraction` arithmetic —
  `EXACT_CERTIFICATE`; the finite problem is the generalized pencil
  `A c = λ G c`, not an ordinary eigenproblem.
- Hodge mass matrices in form degrees 0, 1, 2: degree-1 blocks are
  flat-disk orthogonal (`δ_{nn'}δ_{mm'}/(2(n+1))`), degree-0/2
  weighted — `EXACT_CERTIFICATE`.
- OPEN: spectral convergence, compatible finite de Rham complex,
  transfer to Q6, any perceptual claim.

## F. D6 sheaf / binocular benchmark (#1406–#1413)

- Exact spherical-log disparity `Δ_c = Log_c(r_R) − Log_c(r_L)` on
  `T_cS²`: `EXACT_CERTIFICATE` feature definition.
- Block Bochner–Weitzenböck: for the tested orthogonal degree-zero
  connections `F = 0`, `B = A` identically — `PROVED` for that
  operator class; **not** a discovery of vanishing ocular curvature.
- Learned non-orthogonal sheaf: worsens held-out error
  (+0.002, paired bootstrap CI excludes 0) — `NUMERIC`, reported as
  a negative result.
- Constrained direction-shared sheaf (5 seeds): beats the
  over-flexible edgewise fit but remains slightly worse than the
  ordinary graph / orthogonal sheaf — `NUMERIC`.
- GazeBaseVR (#1413): ingestion + quality-control protocol only;
  **no real-data benchmark exists yet**.
  the real-data benchmark now exists — see §J (PR #1432).
- Learned non-orthogonal sheaf v2 (PR #1430): benchmark on 2,025
  stimuli, 58/64 Q6 states observed in training, ~78.4% of mass in
  the 49-sector; mean relative error ordinary graph 12.1391%,
  spherical sheaf 12.1393%, **learned sheaf 12.3406%** — learning
  restrictions does NOT beat ordinary diffusion (`NUMERIC` negative
  result, PR open/not mergeable at time of writing).
- D0–D6 architecture (PR #1429): seven model *levels*, not spatial
  dimensions — D0–D3 ordinary geometry, D4 discrete Q6, D5 light
  propagation, D6 observation/reconstruction; linked by explicit
  audited operators.
- Bochner–Weitzenböck on Q6 (PR #1431): `A = B + F`; for the Q6
  Laplacian with Levi-Civita orthogonal degree-zero transports
  `F = 0`, `B = A` — `EXACT` for that operator class; does NOT
  imply vanishing geometric curvature. Direct link to the
  Guadagnuolo programme.

## G. Q6 trajectory/dynamics audit summary (#1384–#1404)

- Zone→T map (8 zones ↔ F₂³): `EXACT_CERTIFICATE`.
- Channel MI `I(S;Z₆₄) ≈ 3.02 bit`; disparity component alone
  ~0.24 bit — `NUMERIC`.
- Trajectory occupancy: ~5–7 of 64 states per trajectory;
  self-loop ~99.5–99.7% at `dt = 2 ms` — `NUMERIC`.
- Phase information ~0.20–0.27 bit; trajectory distinguishability
  L1 ≈ 0.39 — `NUMERIC`.
- Spherical vs pinhole eye: >99.9% agreement on Q6 states —
  resolution, not eye geometry, is the bottleneck (`NUMERIC`).
- Threshold placement (uniform/golden/supergolden vs certified):
  placement = coverage choice, no discriminative gain —
  `NUMERIC`/`CONDITIONAL`.
- Extended state `(q_t, Δq_t)`: canonical encoding, ≈0.001 bit
  extra history, no predictive gain — `NUMERIC`; Markov-2 `OPEN`.
- Coupling: 100-trajectory LHS ensemble — mono-eye event rate
  ~1.03% (CI 0.97–1.09%), refined grid ~1.86%; `vz0` dominant
  dose-response (Pearson −0.99); sectors 7_L/7_R populable,
  resolution-dependent — `NUMERIC`; not a physical constraint.
- Event partition {1,7_L,7_R,49} ≠ ANOVA projectors
  {V₀,V_L,V_R,V_M} — both analyses exist; do not conflate.
- Zone map is non-injective on XYZ: 20/64 zone pairs reached,
  all with collisions (PR #1403) — `FALSE_NONINJECTIVE` for
  metric reconstruction.

## H. Fibonacci/Zeckendorf ↔ Q6 (notes 14/19/24)

- `a(L) = F_{L+2}` binary strings without consecutive 1s; L=4 gives
  F₆ = 8 = |T| — exact count.
- Positional map `n = 8a+b` is a **tautology** (republishes binary
  indexing); sector shadow is arithmetic, not dynamical.
- Non-tautological injective code exists; none preserves the group
  law (exponent obstruction 2 vs 64); Fibonacci addition is not
  finite-state automatic — `OPEN` for canonical map.

## I. Minkowski / cyclotomic branch (note 16)

- `K = ℚ(ζ₁₅) = ℚ(ζ₃, ζ₅)`, `[K:ℚ] = 8`, Galois group `(ℤ/15)*`
  → C⁴; lattice rank 8 in ℝ⁸.
- Covolume `70.3125 = 2⁻⁴·√1265625`; discriminant
  `1265625 = 3⁴·5⁶`; subfield covolumes match ℚ(ζ₃), ℚ(√5) —
  `EXACT_CERTIFICATE`.
- **No** cut-and-project window, quasicrystal, or Q6 map —
  parallel branch only.

## J. GazeBaseVR empirical validation (PR #1432, note 51)

- Archive verified: MD5 `048c04b00fd64347375cc8d37b451a22`
  matches the official Figshare record (DOI
  10.6084/m9.figshare.21308391); full CRC PASS; 5020 recordings,
  407 unique participants, tasks VRG/PUR/VID/TEX/RAN at 250 Hz.
- Protocol: certified zone→T map applied unchanged to per-eye
  deviation-from-stimulus; joint states `t_L·8+t_R` from paired
  samples only; participant-held-out split; baselines =
  persistence, marginal product, factored Markov, continuous
  persistence/linear; negative control = time-shuffle.
- First NUMERIC results (24-subject seeded ensemble, 3.8M
  transitions): 63/64 joint states occupied; MI(L,R)=0.22 bit;
  joint Markov log-loss 0.446 vs factored 0.458 vs marginal
  1.656; on change-only transitions the change-gated Markov
  reaches accuracy 0.517 / log-loss 0.905 vs marginal 0.287 /
  1.608. VID/TEX excluded (no stimulus channel).
- Status: dataset results `NUMERIC`; physiological validation
  `OPEN`. GazeBaseVR is an *available* validation dataset —
  it has not validated Q6.

## K. PR-by-PR status table (as of 17 Dec 2026)

| PR | Subject | Headline status |
|----|---------|-----------------|
| #1349 | C60↔A₅ bijection | constructed; interpretation OPEN |
| #1384 | zone→T map | EXACT_CERTIFICATE |
| #1385 | channel MI | NUMERIC |
| #1390/#1391 | dynamics bridge / spherical eye | NUMERIC; prediction OPEN |
| #1395 | threshold placement | NUMERIC/CONDITIONAL |
| #1397 | extended state (q,Δq) | EXACT encoding; no gain; Markov-2 OPEN |
| #1398 | coupling origin | NUMERIC; 7_L/7_R populable |
| #1399 | triangle vs vesica | EXACT; generic ≠ vesica |
| #1400 | G1 PL boundary atlas | EXACT combinatorial model (chosen atlas) |
| #1401/#1404 | coupling stability / seed-ablation | NUMERIC; vz0 dominant |
| #1402/#1403 | eccentricity / XYZ-vs-zones | NUMERIC / FALSE_NONINJECTIVE |
| #1406–#1410 | D6 spherical disparity + sheaf series | EXACT feature; NUMERIC benchmarks; no sheaf gain |
| #1413 | GazeBaseVR ingestion | protocol only |
| #1432 | GazeBaseVR × Q6 validation | provenance EXACT; NUMERIC results; OPEN physiology |
| #1414 | C60 native cell complex + sheaf | EXACT complex; learning OPEN |
| #1415 | celestial 64-cell grid | EXACT construction |
| #1417–#1419 | Zernike Gram/stiffness/Hodge masses | EXACT_CERTIFICATE; transfer OPEN |
| #1422 | presentation audit (note 44) | merged |
| #1426 | 50-min talk script v1 | merged; post-merge commits carried to v2 branch |
| #1427 | vesica binary completion (note 50) | C1_sphere only canonical eye-specific bit; joint (T_L,T_R) coverage 10–20/64 on grid — NUMERIC |
| #1428 | disparity-stratified 49-sector audit | C1 joint support 12/64 across all |disparity| tertiles; mixed-design rank 11/49 (saturates m−1 bound) — NUMERIC |
| #1429 | D0–D6 multidimensional architecture | architecture doc; levels not spatial dims |
| #1430 | learned binocular sheaf benchmark | negative result: learned 12.3406% > graph 12.1391% — NUMERIC |
| #1431 | Bochner–Weitzenböck on Q6 | F=0, B=A for LC orthogonal transports — EXACT for that class |

*CI note:* PRs #1406/#1407 had a trivial test-regex failure
(`antipodal` vs `antipodes`), fixed on-branch; older research PRs
(#1074, #1215, #1236, #1281, #1287, #1297) carry stale or
compute-heavy checks — see issue discussion, not part of this talk.
