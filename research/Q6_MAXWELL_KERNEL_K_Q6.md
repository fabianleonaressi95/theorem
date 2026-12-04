# K_Q6[A]: finite Maxwell kernel on the cubical Q6 complex

WP from the #779 coordination comment (2026-12-04): construct the
discrete gauge operator `K_{Q6}[A]` with gauge invariance and a first
reproducible numerical test — **no α, no Wyler/Pellis normalization**.

## 1. Gauge variables and conventions

Cochain complex from `src/rgs_q6_equivariant_cochains.build_q6_cochain_complex()`
(64 vertices = F₂⁶, 192 edges = 6 directions × 32, 240 square faces):

| space | dim | matrix | map |
|---|---|---|---|
| C⁰ vertex cochains λ | 64 | — | gauge parameters |
| C¹ edge/link cochains A | 192 | `d0 = D0` (192×64) | `(d0λ)_e = λ_head − λ_tail` |
| C² face cochains F | 240 | `d1 = D1` (240×192) | `(d1A)_f = Σ_{e∈∂f} ±A_e` |

Gauge action: `A ↦ A + d0 λ = A + D0 @ λ` (column convention).
Curvature: `F = d1 A = D1 @ A` — plaquette fluxes, integer for
integer A.

**Exactness:** `d1 d0 = D1 @ D0 = 0` over ℤ (integer matrices,
verified exactly — `d1_d0_zero_exact`).

## 2. The kernel K_Q6

```
K = d1ᵀ W d1 ,   W = I₂₄₀ (unit plaquette weights)
S[A] = ½ Fᵀ W F = ½ Aᵀ K A
```

- `K` is 192×192, **symmetric** and **positive semidefinite** by
  construction (`K = BᵀB` form with `B = √W D1`).
- `K d0 = d1ᵀ W (d1 d0) = 0` **exactly over ℤ** — gauge directions
  are exact zero modes for *any* face weight W.
- Face weights W: `I` chosen as the canonical convention; the
  construction is W-independent for the gauge/kernel statements.
  Alternative weight choices (e.g. Hodge-dual weights) are an OPEN
  convention choice, documented not silently fixed.
  are exact zero modes for any W; K is PSD when W is symmetric PSD.
- Face weights W: `I` chosen as the canonical convention. The module
  accepts only symmetric positive-semidefinite W; this ensures K is PSD.
  Alternative Hodge-dual weights remain an OPEN physical convention.

## 3. Hodge sectors (β₁ = 0 — acyclic complex)

| sector | definition | dim | role |
|---|---|---|---|
| exact | `im d0` | 63 | **gauge zero modes** (ker K) |
| coexact | `ker d0ᵀ` | 129 | physical sector (Coulomb slice) |
| harmonic | `ker d1 ∩ ker d0ᵀ` | **0** | none on Q6 |

`rank(D0)=63, rank(D1)=129`; 63+129 = 192 fills C¹ orthogonally.
The rank-129 coexact space carries the saturated integer cycle
lattice used in the fibre-quotient work.

**Spectrum of K (192×192, numeric):**
- kernel: 63 zero eigenvalues = exact sector;
- coexact eigenvalues are **all integers**:
  `{4:15, 6:40, 8:45, 10:24, 12:5}` — sum 129.
- top eigenvalue `12` has multiplicity **5** — precisely the D5
  five-mode sector `ker(D1ᵀD1 − 12I)` of the quotient work.
- `K|_coexact` is positive definite, `min = 4`.

So the "D5" label now has two consistent meanings: five top modes
at the top of an integral ladder 4–6–8–10–12.

## 4. Quotient quadratic forms: edge-norm vs plaquette-norm

Two natural Gaussian weights on the integer cycle lattice
(`A = a·cycles`, `a ∈ ℤ¹²⁹`):

| weight | Gram on a-space | Schur complement S |
|---|---|---|
| edge/Wilson-Gaussian `exp(−‖A‖²/2β)` | `M = C·Cᵀ` | `S = 32(I₅+U₅)` |
| plaquette/Maxwell `exp(−AᵀKA/2β)` | `M_K = C·K·Cᵀ` | `S_K = S/12` (exact) |

**S⁻¹ is the precision (kinetic operator), S the covariance**.
The audit constructs a saturated fiber basis N for ker(Pᵀ) and a right
inverse Q with PᵀQ=I. In coordinates a=Qq+Nz, it forms the full block
precision and integrates out z by the explicit Schur complement

`K_eff = QᵀM_KQ − QᵀM_KN(NᵀM_KN)⁻¹NᵀM_KQ`.

This is checked exactly over Q against `(PᵀM_K⁻¹P)⁻¹`. The fiber
precision determinant and the exact squared coordinate Jacobian
`det(NᵀN)/det(PᵀP)` are reported; their ratio fixes the Gaussian
fiber prefactor up to the conventional `(2πβ)^62` factor.

Result: the plaquette quotient covariance is **exactly S/12**, so its
precision is exactly 12 times the edge-norm precision. This is a finite
Gaussian statement on the specified quotient coordinates, not yet a
continuum coupling or a classical measure identification.
The fiber minimum action is `qᵀS⁻¹q` resp. `qᵀS_K⁻¹q`:
**S⁻¹ is the precision (kinetic operator), S the covariance** —
the two are never conflated.

Result: the plaquette quotient precision is **exactly 12 times** the
edge-norm precision — the factor being the top Hodge eigenvalue.
The normalization ambiguity between the two actions is therefore a
single rational factor, not a free parameter.

### Why the factor is forced (mechanism, proved)

Let `V` be the 192×5 rational basis of the eigenvalue-12 eigenspace
(`KV = 12V`, `V ⊂ ker D0ᵀ`), `C` the 129×192 integer cycle basis,
`P = mode_map = C·V` (verified exactly). For the edge Gram
`M = C·Cᵀ`, the matrix `CᵀM⁻¹C` is the **orthogonal projector**
`Π_coexact` onto `ker D0ᵀ ⊂ R¹⁹²`.

**Claim:** every Gaussian fiber minimizer `A* = a*C` lies in
`span(V)`. Proof: `A*·u = a*·(Cu)` vanishes for all `u ⊥ V` iff
`Cu ∈ ker(PᵀM⁻¹)`, i.e. `PᵀM⁻¹Cu = VᵀΠ_coexact u = 0`. For `u ⊥ V`,
`Π_coexact u = u − Π_exact u` with `Π_exact u ∈ im d0`; since
`V ⊂ (im d0)⊥` (coexact ⊥ exact), `VᵀΠ_exact u = 0` and
`Vᵀu = 0`, hence `VᵀΠ_coexact u = 0`. ∎

On `span(V)`, `K = 12·I`, so the plaquette cost of the minimizer is
exactly `12 ×` its edge cost → `min_K = 12·min_edge` →
`S_K⁻¹ = 12 S⁻¹` → `S_K = S/12`. The same argument with the
`K`-orthogonal projector (using `K⁻¹V = V/12` and `VᵀD0 = 0`) proves
the plaquette-metric minimizer is also a top-mode field.

Numerical confirmation (seed 1): both minimizers project onto
`span(V)` with residual ~1e-15 and coincide (`‖A_K‖/‖A*‖ = 1`);
`A*ᵀKA*/A*ᵀA* = 12.000000000000002`.

## 5. Reproducible tests

`tests/test_q6_maxwell_kernel.py` — 5 tests, deterministic seed
`tests/test_q6_maxwell_kernel.py` — 7 tests, including exact SymPy ranks, deterministic seed
20261204:

- `d1_d0 = 0`, `K d0 = 0` over ℤ; K symmetric; PSD; nullity = 63.
- Gauge invariance: random `A ∈ ℝ¹⁹²`, integer `λ ∈ ℤ⁶⁴` —
  curvature `d1(A+d0λ) = d1A` to 1e-12, action invariant to 1e-9 rel.
- Coexact basis (129×192) spans `ker D0ᵀ` to 1e-10; `K|_coexact`
  SPD, top eigenvalue 12 ×5, all eigenvalues integral in {4,…,12}.
- Full audit `audit_q6_maxwell_kernel()` — 11/11 checks pass.

## 6. What remains for a continuum Maxwell limit

A finite graph proves nothing about 4D continuum. Required, in order:

1. **Refinement/scaling theorem**: a sequence of complexes
   `Q6 → refined` with mesh → 0, Hodge operators converging to the
   continuum Hodge Laplacian (FEEC-style; the repo has
   `projects/de_rham_benchmark/` infrastructure for exactly this).
2. **Dimensional reduction**: Q6 is 6-dimensional combinatorial;
   a 4D physical sector must be identified (e.g. via the
   Euclidean-time construction `rgs_q6_euclidean_time_wilson` or a
   Kaluza–Klein-type projection) — OPEN.
3. **Coupling normalization**: β ↔ g² convention must come from the
   action, not be fitted; the factor-12 ambiguity between edge and
   plaquette actions is now exact but its physical reading is OPEN.
4. **Gauge fixing on the lattice**: Coulomb slice `ker D0ᵀ` used
   here; Faddeev–Popov/Gribov analysis absent — OPEN.

## Epistemic ledger

| claim | status |
|---|---|
| `d1 d0 = 0`, `K d0 = 0` over ℤ | EXACT_CERTIFICATE |
| K symmetric PSD, `K = D1ᵀD1` | EXACT (BᵀB form) + numeric spectrum |
| ker K = im d0 (dim 63), coexact dim 129, harmonic = 0 | EXACT (rank/nullity) + numeric |
| coexact spectrum `{4:15,…,12:5}` integral | NUMERICALLY_VERIFIED (eigvalsh, 1e-8) |
| gauge invariance of action | NUMERICALLY_VERIFIED (exact for integer λ) |
| `S_K = S/12` plaquette vs edge Schur | EXACT_CERTIFICATE (`is_exactly_S_over_12`, tr=80/3, det=2¹⁶/3⁴) |
| `S_K = S/12` plaquette vs edge covariance | EXACT_CERTIFICATE |
| explicit block Schur precision equals `(PᵀM_K⁻¹P)⁻¹` | EXACT_CERTIFICATE |
| fiber determinant and squared coordinate Jacobian | EXACT_CERTIFICATE |

| fiber ground state lies in eigenvalue-12 eigenspace (both metrics) | PROOF SKETCH ABOVE + NUMERIC 1e-15 — linear-algebra argument complete, formal write-up pending |
| `covol²(im_Z P) = 192²` = edge-count² | EXACT_CERTIFICATE; interpretation = covolume of cycle lattice projected onto D5 mode space; mechanism OPEN |
| continuum 4D Maxwell limit | OPEN — needs refinement theorem |
| α / Wyler / Pellis normalization | NOT ADDRESSED — forbidden input |

## Files

- `src/q6_maxwell_kernel.py` — construction + audit
- `tests/test_q6_maxwell_kernel.py` — 5 tests
- `tests/test_q6_maxwell_kernel.py` — 7 tests
- `audits/audit_q6_d5_schur_propagator.py::build_q6_plaquette_schur_complement`
  — exact plaquette Schur complement
- Related: `docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md`,
  `research/WYLER_D5_JITTERBUG_BRIDGE_VERIFICATION.md`
