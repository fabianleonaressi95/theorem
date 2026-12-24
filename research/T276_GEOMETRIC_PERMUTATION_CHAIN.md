# T276 — Geometric Permutation Chain + Arithmetic Bridge + Jessen Rigidity

Three autonomous audits on branch `research/devin-t276-geometric-permutation-chain`:

| Audit | Script | JSON | Status |
|---|---|---|---|
| T276 core | `scripts/audits/t276_geometric_permutation_chain.py` | `T276_GEOMETRIC_PERMUTATION_CHAIN.json` | PASS |
| T276-A2 arithmetic | `scripts/audits/t276a_arithmetic_bridge.py` | `T276A_ARITHMETIC_BRIDGE.json` | PASS |
| T276-B Jessen rigidity | `scripts/audits/t276b_jessen_rigidity.py` | `T276B_JESSEN_RIGIDITY_DEHN_STOTT.json` | PASS |
| T276-C functional-arithmetic | `scripts/audits/t276c_functional_arithmetic.py` | `T276C_FUNCTIONAL_ARITHMETIC.json` | PASS |

Tests: `tests/test_t276_geometric_permutation_chain.py` — 27 tests, all PASS.

## 1. Geometric permutation chain (O ↔ CO ↔ I ↔ J ↔ O)

Solids built from exact coordinates; symmetry groups computed as explicit
vertex permutations (signed-permutation matrices for O/CO/J, icosahedral
rotations + inversion for I).

| Solid | Vertices | Symmetry on vertices | Group |
|---|---|---|---|
| O | 6 | 48 | O_h |
| CO | 12 | 48 | O_h |
| I | 12 | 60 rot / 120 full | A_5 / I_h |
| J | 12 | 24 | T_h (pyritohedral) |

Arrow classifications (no bare bijection counted as a transformation):

- **O → CO**: COMBINATORIAL_CORRESPONDENCE + TRUNCATION. Verified
  pointwise: the 12 cuboctahedron vertices are exactly the directions of
  the 12 octahedron edge midpoints (rectification).
- **CO → I**: no similarity (symmetry orders 48 vs 120, edge counts
  differ). Continuous deformation = CONDITIONAL on the prior Stachel
  M_O audit (1-DOF local mobility certified there; global continuation
  OPEN).
- **I → J**: COMBINATORIAL_ISOMORPHISM (explicit iso map certified) +
  DISTINCT METRIC REALIZATION. Not similar: I has one edge length, J has
  two (√6 and 4). Of the 120 transported I_h operations, exactly 24
  preserve J geometry = T_h. Jitterbug reachability: OPEN.
- **J → O**: no certified direct relation (graphs non-isomorphic,
  symmetry groups differ). OPEN.

## 2. Jessen independent certification

- 12 vertices = cyclic permutations of (±2, ±1, 0); 30 edges
  (24 × √6 short + 6 × 4 long concave); 20 triangular faces
  (8 equilateral + 12 isosceles obtuse).
- Oriented dihedral census: **+90° on 24 short edges, −90° on all 6
  long edges** — i.e. interior dihedrals 90° convex / 270° reflex.
- Signed volume = **20.0** exactly (numeric certificate).
- Rigidity matrix rank **29** → nullity 7 = 6 rigid modes + **1
  infinitesimal mechanism** (explicit vector extracted): the "shaky"
  property certified, not assumed.
- Self-stress space dimension **1** (Maxwell count 30−29=1): unique
  prestress with opposite signs on short vs long edges — the
  tensegrity strut/cable split.
- Dehn invariant **zero**: all dihedral angles are π/2 mod π (rational
  multiples of π), so the invariant in R⊗(R/πZ) vanishes; by Sydler,
  Jessen is scissors-congruent to a cube of edge 20^{1/3} ≈ 2.7144
  (volume equality certified numerically; NOT a continuous deformation).

## 3. Coxeter–Stott parametric family (new)

Family V(s) = cyclic permutations of (±s, ±1, 0), 12 points:

- s → 0: degenerates to the 6 octahedron vertices;
- **s = 1: cuboctahedron**;
- **s = φ = (1+√5)/2 ≈ 1.61803: regular icosahedron** (30 shortest
  edges equal to spread < 1e-6);
- **s = 2: Jessen icosahedron** (vertex set verified identical).

All sampled members are weakly convex (all 12 vertices extreme); the
nonconvexity of Jessen appears in the 6 reflex dihedral edges, not in
vertex position.

## 4. C60 and 600-cell branches

- C60: 60 vertices = truncation points on oriented icosahedron edges
  (bijection certified); A_5 action on C60 vertices is **equivariant**
  with the icosahedron edge action for all 60 rotations; full group
  I_h order 120 with inversion.
- 600-cell: 120 vertices in R⁴ from 2I quaternions; regular action of
  2I order 120. Explicitly distinguished from C60 (dimension, group,
  combinatorics differ).

## 5. Q6 bridge

- A_5 ↪ S_6 via its outer action on the six Sylow-5 subgroups
  (kernel trivial, homomorphism verified).
- S_6 permutes the six bit positions → action on all 64 Q6 states:
  Hamming distances preserved (exhaustive check), commutes with
  v ↦ 63−v.
- Orbit sizes: **1+1+6+6+10+10+15+15 = 64** — matches the previously
  reported decomposition.

## 6. Arithmetic bridge (T276-A2)

- **Root matrix**: squared-distance spectra per solid. O needs √2;
  CO needs √2,√3 (via √6); I/C60/600-cell live in Q(√5) (all squared
  distances expressed as a+b√5 with small rational coefficients);
  **Jessen needs √6, √14 and √5** — √14 = √(2·7) is OUTSIDE
  Q(√2,√3,√5): the naive five-root common-field thesis is partially
  REFUTED, and the prime 7 enters the geometry through √14.
- Moment matrices M2 are isotropic (∝ I) for ALL solids including
  Jessen — M2 cannot distinguish the chain members; higher moments
  needed (T277 material).
- Oppenheim/Davenport–Heilbronn: our quadratic forms have integer
  coefficients → irrationality hypothesis FAILS; applicability
  REFUTED, counts reported as NUMERIC only.
- Cubic-field discriminant counts: small-range illustration of the
  Davenport–Heilbronn linear density (NUMERIC_CONDITIONAL; polynomial
  counts, no field-isomorphism dedup).
- Class number one: Minkowski certificates for Q(√2), Q(√3), Q(√5),
  Q(√6), Q(√14) — discriminants 8, 12, 5, 24, 56; all prime ideals
  below the Minkowski bound shown principal via explicit norm-equation
  witnesses.
- Eisenstein integers: 7 = N(2−ω), |2−ω|² = 7 — second arithmetic
  route to √7 alongside Gauss sums.
- Gauss sums mod 7: |τ(χ)|² = 7 verified numerically for characters of
  orders 2, 3, 6.
- Davenport–Heilbronn period-7 coefficients verified against the
  Balanzario–Sánchez-Ortiz table; non-multiplicativity witness
  a₂a₃ ≠ a₆ confirms NO Euler product. The
  "unique-series-with-functional-equation" claim is CITED, not
  reproved.
- Fano difference set {0,1,3} ⊂ Z/7: Steiner axioms verified
  EXACTLY; explicit isomorphism to the repo Fano plane (points 1–7)
  constructed by backtracking.
- Q6 trigram Fourier operator: F₇⊗F₇ on the 49 mixed sector
  (1+7+7+49), identity on boundary; unitarity error ~1e-14.
  **Commutators with the Q6 hypercube Laplacian and with the
  complement involution are NONZERO** — this particular embedding is
  certified incompatible; a compatible operator remains OPEN (T277).

## 7. T276-C: functional-arithmetic intertwining

- **Th action on Jessen mechanism/stress**: the unique self-stress is
  invariant under all 24 pyritohedral operations; the infinitesimal
  mechanism transforms as the **trivial 1-dimensional representation**
  (overlap +1 with itself under every op).
- **Period-7 DH coefficients**: additive DFT on Z/7 computed; the
  coefficient vector restricted to F_7^× decomposes **purely into the
  order-6 character pair (m1, m5)** — the series genuinely needs the
  C6 character structure, not just the additive group.
- **Incidence spectra**: Fano point-line NN^T has eigenvalues {9, 2×6}
  — √7 does NOT appear there (honest negative); the √2 lives in the
  **Heawood adjacency spectrum** {±3, ±√2}. So √14 = √2·√7 combines
  factors from *different* spectral sides — no single incidence operator
  produces it.
- **Q6 sectors**: the hypercube Laplacian does NOT preserve the
  1+7+7+49 trigram split (block norm > 0 certified); only 36/720 S6
  elements preserve the two-trigram partition, so a generic A5→S6
  action mixes sectors.
- **Fourth-order invariants**: M2 frame potential is 1/3 for ALL
  solids (isotropic); the 4th-order frame potential distinguishes them:
  I = 0.2, Jessen = 0.20533, CO = 0.20833, C60 = 0.2 — **first
  certified discriminator between icosahedron and Jessen**.
- **Chord operator law** (repo result, numeric recheck):
  Δ_θ^TΔ_θ = 4sin²(θ/2)I verified at 120°/144°; pentagon
  diagonal/side ratio = φ exactly.
- **Common intertwiner: OPEN.** No exact intertwiner between the
  Jessen mechanism space, the mod-7 function space and the Q6 operators
  was found; the certified obstructions (sector mixing, distinct
  spectra, √7 absent from Fano incidence) are themselves results.

## Epistemic summary

- EXACT/NUMERIC_CERTIFICATE: all incidence counts, group orders,
  permutation actions, Jessen geometry/rigidity/self-stress/volume,
  Stott family landmarks, Fano difference set, class-number-one
  certificates, Q6 orbit decomposition.
- CONDITIONAL: CO→I flex (prior Stachel audit), cubic-field density
  illustration.
- CITED: DH period-7 functional equation uniqueness.
- OPEN: Jessen reachability on the audited Jitterbug branch, J→O
  bridge, Th vs 2T abstract isomorphism, compatible Q6 operator
  (T277), physical Anti-Twin/Möbius properties.
- REFUTED: five-root common field (√14 needed); Oppenheim applicability.
