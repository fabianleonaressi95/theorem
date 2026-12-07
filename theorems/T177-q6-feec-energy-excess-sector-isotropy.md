# T177 — FEEC Energy Excess: Full-Spectrum Isotropy and Oriented Monomial Covariance

Status: NUMERICALLY VERIFIED at refinements n=2,3,4 (spectral and covariance residuals ~1e-12–1e-13).
Exact-arithmetic certificate not yet run. Structural claims below
are finite-complex statements, not continuum results.

Resolves and extends the "two triplets" question: the refinement
energy excess `G_n` of the FEEC prolongation is (i) scalar on EVERY
Hodge eigenspace of the edge operator `A1`, (ii) a polynomial in
`A1`, and (iii) covariant under the SIGNED automorphism action of
`Aut(Q6) = Z2^6 ⋊ S6` on edges — covariance under the monomial
(signed-permutation) representation, i.e. membership in the
CENTRALIZER of that representation. Terminology note: this
centralizer is NOT yet proved to be a Bose–Mesner algebra — that
requires orbital structure, closure under matrix and Hadamard
products, and association-scheme regularity. Until then the
precise name is "commutante della rappresentazione monomiale
orientata di Aut(Q6)".

## 1. Setup

Coarse complex: Q6 2-skeleton at n=1 (64 vertices, 192 edges,
240 faces). Fine: n-by-n face subdivision at n=2,3,4. Prolongations
`I_k = P_k/n^2` from `audit_q6_feec_commuting_prolongation.py`.
Codifferentials and masses from `assemble_l2_masses` — the
STRATIFIED convention (not flat-cube `G^{⊗6}`; see T173 §1).

    R_n = δ_f I_1 − I_0 δ_c        (fine verts × 192)
    G_n = R_nᵀ M_{0,f} R_n          (192×192)
    A1   = M1 d0 M0⁻¹ d0ᵀ M1 + d1ᵀ M2 d1   (edge Hodge operator)

## 2. Full edge spectrum of A1

192 eigenvalues, 11 distinct eigenvalues:

| λ | dim | sector | vertex-sector origin |
|---|---|---|---|
| 12/7 ≈ 1.7143 | 6 | exact | V_1 (k=1) |
| 24/13 ≈ 1.8462 | 15 | coexact | — |
| 72/22 ≈ 3.2727 | 40 | coexact | — |
| 312/79 ≈ 3.9494 | 15 | exact | V_2 (k=2) |
| 16/3 ≈ 5.3333 | 45 | coexact | — |
| 132/19 ≈ 6.9474 | 20 | exact | V_3 (k=3) |
| 60/7 ≈ 8.5714 | 24 | coexact | — |
| 144/13 ≈ 11.0769 | 15 | exact | V_4 (k=4) |
| 72/5 = 14.4 | 5 | coexact | — |
| 84/5 = 16.8 | 6 | exact | V_5 (k=5) |
| 24 | 1 | exact | V_6 (k=6) |

The six exact eigenspaces are precisely the d0-images of the six
nonconstant T173 vertex sectors V_1..V_6 (dims C(6,k): 6,15,20,15,6,1
= 63 = rank d0). The five coexact eigenspaces (dims 15,40,45,24,5
= 129) complete the edge space. V_0 (constants) maps to zero.

## 3. Energy-excess eigenvalues b_λ(n) = G_n|_{eigenspace λ}

Within every eigenspace all B_n eigenvalues coincide to ~1e-15 —
`G_n` acts as the SCALAR b_λ(n) on each eigenspace. Since the
11 eigenvalues are distinct and `[G_n, A1]` is approximately
`5.6e-13` (n=2), `7.0e-13` (n=3), and `1.4e-12` (n=4), this means

    G_n = f_n(A1),   f_n(λ) = b_λ(n),

a polynomial of degree ≤ 10 interpolating the eleven values.

### n = 2 (fine 496/1344/960)

| λ | sector | dim | b_λ(2) |
|---|---|---|---|
| 12/7 | exact | 6 | 243/140 ≈ 1.73571 |
| 24/13 | coexact | 15 | 0 |
| 72/22 | coexact | 40 | 0 |
| 312/79 | exact | 15 | 2.80722 |
| 16/3 | coexact | 45 | 0 |
| 132/19 | exact | 20 | 3.13013 |
| 60/7 | coexact | 24 | 0 |
| 144/13 | exact | 15 | 2.57272 |
| 72/5 | coexact | 5 | 0 |
| 84/5 | exact | 6 | 1.12208 |
| 24 | exact | 1 | 0 |

ALL five coexact eigenspaces vanish identically (max |b| ~ 1e-15);
the top exact sector λ=24 also vanishes. Excess lives entirely in
the five lower exact sectors.

### n = 3 (fine 1408/3456/2160)

| λ | sector | dim | b_λ(3) |
|---|---|---|---|
| 12/7 | exact | 6 | 2.90092 (=30480/10507) |
| 24/13 | coexact | 15 | 0.13881 (=240/1729) |
| 72/22 | coexact | 40 | 0.16655 |
| 312/79 | exact | 15 | 5.41788 |
| 16/3 | coexact | 45 | 0.20672 |
| 132/19 | exact | 20 | 7.47913 |
| 60/7 | coexact | 24 | 0.26997 |
| 144/13 | exact | 15 | 8.83831 |
| 72/5 | coexact | 5 | 0.38400 |
| 84/5 | exact | 6 | 9.28866 |
| 24 | exact | 1 | 9.60000 |

At n=3 every eigenspace carries positive excess; exact sectors
exceed coexact by factors ~4–25, growing with λ.

### n = 4 (fine 2800/6528/3840)

| λ | sector | dim | b_λ(4) |
|---|---|---|---|
| 12/7 | exact | 6 | 4.38994 |
| 24/13 | coexact | 15 | 0.24130 (=756/3133) |
| 72/22 | coexact | 40 | 0.283997 (=378/1331) |
| 312/79 | exact | 15 | 8.14027 |
| 16/3 | coexact | 45 | 0.345679 (=28/81) |
| 132/19 | exact | 20 | 11.25717 |
| 60/7 | coexact | 24 | 0.44262 (=27/61) |
| 144/13 | exact | 15 | 13.48907 |
| 72/5 | coexact | 5 | 0.61714 (=108/175) |
| 84/5 | exact | 6 | 14.62415 |
| 24 | exact | 1 | 15.42857 (=108/7) |

`[G_4,A1] = 1.4e-12`, signed covariance 1.7e-13 — both hold.

### n-dependence (raw values; normalization convention fixed)

Exact λ=12/7: 1.73571 → 2.90092 → 4.38994 (n=2,3,4)
Exact λ=24:   0 → 9.6 → 15.4286
Coex  λ=72/5: 0 → 0.384 → 0.61714

b_λ(n) is NOT decaying in n — it grows. tr(G_n) = 160.4 → 472.6 →
723.3 for n=2,3,4. The growth is dominated by an overall scale;
the meaningful observable is the NORMALIZATION-FREE sector
fraction f_λ(n) = d_λ b_λ(n) / tr(G_n):

| sector | n=2 | n=3 | n=4 |
|---|---|---|---|
| exact total | 100.00% | 94.40% | 93.88% |
| coexact total | ~0% | 5.60% | 6.12% |

Per-sector fractions at n=4 vs n=3 differ by < 0.5 percentage
points for every eigenspace (e.g. λ=132/19: 31.65% → 31.13%;
λ=24: 2.03% → 2.13%). The spectral distribution of G_n over the
A1-eigenspaces is CONVERGING while the total excess grows —
the n=2 coexact zero is a structural annihilation at that single
refinement, and the exact/coexact ratio stabilizes near 94/6.
Whether the limit fractions have a closed form in λ is OPEN.

### Polynomial-coefficient analysis

Writing G_n = Σ_{j=0}^{10} c_j(n) A1^j (interpolation through the
11 eigenvalues), the ratios c_j(4)/c_j(3) ≈ 1.496 ≈ 3/2 are
uniform across all j, while c_j(3)/c_j(2) ≈ 2.1–2.4 (j-dependent).
Consistent with c_j(n) ≈ C_j · h(n) for a common scale h(n) plus
smaller j-dependent corrections — but three n-points cannot fix
h(n); n=5 needed. The monomial basis λ^j is ill-conditioned
(λ up to 24); future work should use a Newton/Chebyshev basis.

## 3b. Signed-lift relators — stabilizer covariance verified; representation lift OPEN

`scripts/audit_q6_signed_rep_relations.py` checks the 11 signed
generator lifts R_g = P_g D_g associated with the generators of
Aut(Q6) = Z2^6 ⋊ S6. The current result is weaker than a genuine
representation: relator words have identity permutation part, but
may retain a nontrivial diagonal sign residual.

- 51/51 relation words (involutions, distant commutation,
  braid, and flip commutation) have identity permutation part and
  residual diagonal sign D_W satisfying D_W G_2 D_W = G_2
  within the numerical tolerance;
- 30/30 wreath relations f_i s_j = s_j f_{s_j(i)} agree up to
  an overall sign, not necessarily exactly;
- therefore the chosen lifts preserve G_2 generator-by-generator
  and their relators land in the diagonal sign stabilizer of G_2.
  This does NOT yet prove a genuine representation of Aut(Q6),
  nor does it establish that the extension is central/projective.
  Exact relator identity, or a consistent rephasing/cocycle
  trivialization, remains OPEN. The finite covariance checks are
  NUMERICALLY VERIFIED.

## 4. Signed covariance and the generated monomial symmetry group

Unsigned test: `max_g ||P_gᵀ G_n P_g − G_n||` = 34.5 (n=2),
88.3 (n=3) — FAILS. This is expected and was traced to the
oriented incidence: `M1` is exactly Aut-invariant (conjugation
error 0.0) but `A1` is not (52.8), because `d0, d1` carry signs.

Signed test: for each of the 11 generators (6 bit-flips + 5
coordinate swaps) of `Aut(Q6)` acting on edges, we solved for a
diagonal sign matrix `D_g = diag(±1)` such that
`D_g (P_gᵀ G_n P_g) D_g = G_n` — i.e. covariance under the
monomial (signed-permutation) representation. Result:

    max signed-conjugation error = 6.9e-14 (n=2), 1.1e-13 (n=3).

The same test on `A1` itself passes at ~4e-14 for all generators.
Hence `G_n` commutes with each of the 11 constructed signed
generator operators, and therefore with the subgroup of monomial
matrices they generate. Because the relators may leave a nontrivial
diagonal sign residual, this subgroup has not yet been identified
with `Aut(Q6)` itself. The precise current statement is generator-wise
signed covariance and membership in the commutant of the generated
monomial subgroup. A commutant is not automatically a Bose–Mesner
algebra; orbital/Hadamard closure and association-scheme regularity
have not been established. Independently, the observed relation
`G_n=f_n(A1)` is a numerical spectral statement.

## 5. Interpretation and limits

- The excess `f_n(λ)` is a *spectral symbol*: one number per
  Hodge eigenspace, not per mode. There is no preferred direction
  inside any sector — consistent with T173's Bose–Mesner
  structure on the vertex side.
- Exact vs coexact discrimination is real and refinement-
  dependent: coexact excess is identically zero at n=2 and
  uniformly smaller than exact-sector excess at n=3,4. The
  normalized sector fractions are close between n=3 and n=4, but
  their limit and any asymptotic ratio remain OPEN.
- The signed-covariance result means any continuum interpretation
  must use the oriented (monodromy-aware) symmetry, not the
  unsigned permutation group — relevant for T176 sheet
  identification.
- NOT shown: an exact-arithmetic certificate for `f_n`; a closed
  form in n and λ; persistence for n≥5 or for the full complex with
  3-cells; any
  physical two-sheet reading.

## 6. Reproduction

    python3 scripts/audit_q6_feec_energy_excess_spectra.py   # default n=2,3
    # n=4 is available through run(n_values=(4,)); substantially more expensive

Tests: `tests/test_q6_feec_energy_excess.py` — 6 tests covering
spectrum coverage (11 eigenspaces, dim sum 192), per-sector
isotropy, exact values at n=2, unsigned-Aut failure (expected),
signed covariance, and `[G_n,A1]` smallness.
