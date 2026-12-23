# T276-D0 — Independent consolidation of T276-B/C exact results

Status: **PASS_T276D0_CONSOLIDATION**
Audit: `scripts/audits/t276d0_consolidation.py`
Data: `research/T276D0_CONSOLIDATION.json`
Tests: `tests/test_t276d0_consolidation.py`

This module re-derives, independently of the T276-C pipeline, the exact
results of T276-B (Jessen rigidity, Stott family) and T276-C (functional
arithmetic) with strict epistemic labels. Nothing here replaces the
historical formulas; it certifies them.

## D0.1 — Period-7 Davenport–Heilbronn function (EXACT_CERTIFICATE)

Source: `docs/research/davenport_heilbronn_mod7_dirichlet_characters.md`
(Balanzario–Sánchez-Ortiz, Math. Comp. 2007).

- α = 1/(2cos(2π/7)) satisfies α³ + 2α² − α − 1 = 0 exactly.
- Coefficient vector (1, −(1+α), −α, α, 1+α, −1) on residues 1..6,
  generator 3 of F₇ˣ ≅ C₆.
- Additive DFT on Z/7Z computed exactly in Q(ζ₄₂): |ĉ(m)|² rational;
  only modes m = 1, 5 nonzero (conjugate pair), m = 0, 2, 3, 4 vanish.
- Gauss sums: |τ(χ)|² = 7 certified; phase identity
  ε = i·t₇, t₇ = √3(2α+1)/3 and the root-number relation hold **exactly**
  in Q(ζ₄₂) — upgrading the repo's previous numeric-only status.
- Additive Fourier frequencies and multiplicative Dirichlet characters
  are kept strictly separate; the multiplicative side enters only inside
  Gauss sums.

## D0.1b — Arithmetic bridge (EXACT + CITED)

- Eisenstein integers: N(2−ω) = 7, 7 = (2−ω)(2−ω̄) since 7 ≡ 1 mod 3;
  h(Q(√−3)) = 1 (PROVED classical, Minkowski bound).
- Dedekind zeta / Dirichlet L facts recorded as PROVED-classical CITED.
- Davenport–Heilbronn cubic-form counting recorded as CITED (not
  re-derived).

## D0.2 — Exact spectra (EXACT_CERTIFICATE)

- Fano incidence NNᵀ = 2I + J verified; point-graph char poly
  (x−9)(x−2)⁶ i.e. eigenvalues 9 (mult 1), 2 (mult 6). √7 absent.
- Heawood adjacency char poly (x−3)(x+3)(x²−2)⁶: eigenvalues
  ±3 (mult 1), ±√2 (mult 6 each). √2 present, √7 absent.

## D0.3 — Fourth-order moments (EXACT_CERTIFICATE in Q(√5))

Coordinates, weights, centering (centroid = 0 verified) and contractions
recorded per solid. M₂ trace = ‖·‖²; frame potential of order 2 is
isotropic (1/3) for all five solids. Order-4 distinguishes:

| solid | fp4      | norm² trace        |
|-------|----------|--------------------|
| O     | 1/3      | 1                  |
| CO    | 5/24     | 2                  |
| I     | 1/5      | 5/2 + √5/2         |
| C60   | 1/5      | 29/18 + √5/2       |
| J     | 77/375   | 5                  |

## D0.4 — Jessen rigidity (EXACT_CERTIFICATE over Q)

- Rigidity matrix rank 29 over Q, nullity 7 (= 6 rigid + 1 mechanism).
- Mechanism vector rational, verified R·u = 0 and orthogonal to rigid
  modes; self-stress nullity 1, verified; Maxwell count true.
- 24 short edges squared-distance 6, 6 long edges squared-distance 16;
  stress sign split long {−1}/short {+1}.
- **OPEN**: this is an *infinitesimal* mechanism; finite flexibility of
  the complete Jessen polyhedron is not decided here.

## D0.5 — 3+3 partition stabilizer (EXACT_CERTIFICATE)

- Ordered 3+3 partitions: stabilizer in S₆ has order 72 = S₃ wr S₂
  description recorded; unordered counted separately.
- A₅ ↪ S₆ has trivial kernel (a5_kernel_size = 1), image order 60.
- Max number of A₅ elements preserving any single partition is 6 < 60:
  **certified obstruction** to an A₅-invariant 1+7+7+49 decomposition
  of the trigram sectors.

## D0.6 — Q6 operator reconciliation (NUMERIC_CERTIFICATE)

- `q6_graph_laplacian()` = 6I − A exactly, matches Δ₀ of the uniform
  cubical complex (max abs diff 0.0).
- Fourth-moment conventions reconciled: RGS bridge uses unnormalized
  sums on raw coords; T276-D0 uses means of central moments; relation
  M4_bridge = n·M4_central verified (cross-check max rel err 0.0).

## Epistemic summary

| part | label |
|------|-------|
| D0.1 | EXACT_CERTIFICATE in Q(ζ₄₂); functional equation/Euler product CITED |
| D0.1b | EXACT (norm/factorization) + PROVED-classical CITED |
| D0.2 | EXACT_CERTIFICATE (integer char polys over Q) |
| D0.3 | EXACT_CERTIFICATE in Q(√5) |
| D0.4 | EXACT_CERTIFICATE over Q; infinitesimal ≠ finite OPEN |
| D0.5 | EXACT_CERTIFICATE (finite permutation enumeration) |
| D0.6 | NUMERIC_CERTIFICATE cross-checks of repo conventions |

## Reproduction

```
PYTHONPATH=. python3 scripts/audits/t276d0_consolidation.py \
    --output research/T276D0_CONSOLIDATION.json
PYTHONPATH=. python3 -m unittest tests.test_t276d0_consolidation -v
```
