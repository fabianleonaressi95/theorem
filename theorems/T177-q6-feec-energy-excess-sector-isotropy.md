# T177 — FEEC Energy Excess: Full-Spectrum Isotropy and Oriented Monomial Covariance

Status: MIXED. The antipode chain-map involution, its mass
isometries, Hodge covariance, and the Z2 grading are CERTIFIED —
exact over Q plus modular certificates (§3c). The spectral
statement `G_n = f_n(A1)` and signed covariance remain
NUMERICALLY VERIFIED at refinements n=2,3,4,5 (residuals
~1e-12–1e-13); exact-arithmetic certificate not yet run for G_n
itself. Structural claims below are finite-complex statements, not
continuum results. Sector fractions have NOT converged by n=5.

Resolves and extends the "two triplets" question: the refinement
energy excess `G_n` of the FEEC prolongation is (i) numerically
scalar on EVERY Hodge eigenspace of the edge operator `A1`, (ii)
numerically represented as a polynomial in `A1`, and (iii)
covariant under each of 11 constructed SIGNED generator lifts
associated with the generators of `Aut(Q6) = Z2^6 ⋊ S6`.
The direct relator check of the signed lifts (§3b) shows that, in
the exhibited gauge, all tested Coxeter/wreath relations hold as
exact matrix identities — the monomial lift is a genuine
representation of `Aut(Q6)` on the tested relations. The
precisely verified object remains the commutant of this monomial
group; an exact-arithmetic certificate is still OPEN. No
Bose–Mesner algebra is claimed: orbital structure,
matrix/Hadamard closure, and association-scheme regularity
remain unproved.

## 1. Setup

Coarse complex: Q6 2-skeleton at n=1 (64 vertices, 192 edges,
240 faces). Fine: n-by-n face subdivision at n=2,3,4. Prolongations
Status: NUMERICALLY VERIFIED at refinements n=2,3,4,5 for spectral
isotropy, polynomial interpolation and covariance of G_n (residuals
~1e-12–1e-13). Separately, the signed-permutation generators form a
genuine representation of Aut(Q6) = Z2^6 ⋊ S6: all defining Coxeter,
flip-commutation and wreath relations are verified by exact integer
matrix products after an explicit global flip-sign gauge. The
covariance of G_n under that representation remains NUMERICALLY
VERIFIED, not exact. Sector fractions have NOT converged by n=5.
All claims are finite-complex statements, not continuum results.

Resolves and extends the "two triplets" question: the refinement
energy excess G_n of the FEEC prolongation is (i) numerically scalar
on every Hodge eigenspace of H1, (ii) numerically represented by a
polynomial in A1, and (iii) numerically invariant under the genuine
monomial representation of Aut(Q6). No Bose–Mesner algebra is claimed:
orbital structure, matrix/Hadamard closure, and association-scheme
regularity remain unproved.
## 1. Setup

Coarse complex: Q6 2-skeleton at n=1 (64 vertices, 192 edges,
240 faces). Fine: n-by-n face subdivision at n=2,3,4,5. Prolongations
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
`5.6e-13` (n=2), `7.0e-13` (n=3), `1.4e-12` (n=4), and `1.4e-12` (n=5), this means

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
points for every eigenspace — an apparent near-freeze that does
NOT survive n=5. Full fraction table (percent of tr(G_n)):

| λ | sector | n=3 | n=4 | n=5 |
|---|---|---|---|---|
| 12/7 | exact | 3.683 | 3.641 | 3.461 |
| 24/13 | coexact | 0.441 | 0.500 | 0.525 |
| 36/11 | coexact | 1.410 | 1.570 | 1.657 |
| 312/79 | exact | 17.196 | 16.881 | 16.264 |
| 16/3 | coexact | 1.968 | 2.151 | 2.281 |
| 132/19 | exact | 31.650 | 31.126 | 30.579 |
| 60/7 | coexact | 1.371 | 1.469 | 1.566 |
| 144/13 | exact | 28.052 | 27.972 | 28.232 |
| 72/5 | coexact | 0.406 | 0.427 | 0.457 |
| 84/5 | exact | 11.792 | 12.131 | 12.691 |
| 24 | exact | 2.031 | 2.133 | 2.286 |
| **exact total** | | 94.40 | 93.88 | **93.51** |
| **coexact total** | | 5.60 | 6.12 | **6.49** |

n=5 (fine 4672/10560/6000): `[G_5,A1]=1.4e-12`, signed covariance
1.9e-13 — both structural properties persist. tr(G_5)=994.6.

Convergence status: fractions are STILL DRIFTING at n=5 (exact
total 94.40→93.88→93.51; coexact 5.60→6.12→6.49). Extrapolations
f(n)=f∞+a/n and f∞+a/n+b/n² through n=3,4,5 give inconsistent
limits (e.g. λ=132/19: 26.7 vs 28.4) — no convergence law
identified. Either the rate is slower than 1/n (this is a
2-skeleton subdivision, not a standard shape-regular FEM family)
or the limit does not exist in this normalization. Whether a
closed form for f_λ(∞) exists is OPEN; n=6+ or a structural
normalization of R_n is required first.

### 3c. Antipode chain map and Z2 grading — canonical, exact

The central inversion `v -> 1-v` on the 6-cube induces operators on
ALL cochain degrees, certified EXACTLY in integer/rational
arithmetic (`scripts/certify_q6_antipode_chain_map.py`, artifact
`audits/Q6_ANTIPODE_CHAIN_MAP_CERT.json`):

- `J0` on C0: unsigned vertex permutation (64);
- `J1 = -P_e` on C1: edge permutation with UNIFORM sign -1 — the
  orientation-induced sign (antipode reverses every canonical edge
  orientation since 6 is even). NO sign-solving needed: `-P_e`
  already commutes with `A1` — the antipode is the unique
  UNSIGNED-symmetric lift among Aut(Q6) generators;
- `J2` on C2: signed face permutation (240), signs uniquely fixed
  by the intertwining requirement (0 failures, 0 extra entries).

Verified exactly over Q:

    J1 d0 = d0 J0,   J2 d1 = d1 J1      (chain maps, exact over Z)
    J_k^2 = I,  k=0,1,2                (involutions, exact over Z)
    J_k^T M_k J_k = M_k,  k=0,1,2      (mass isometries, exact over Q)
    [J1, A1] = 0,  J1^T A1 J1 = A1      (Hodge covariance, exact over Q)
    [J1, G_2] ~ 6e-15                   (NUMERIC ONLY — float residual,
                                         not part of the exact certificate)

Spectral grading: `J1` acts as scalar `s_lambda = +/-1` on EACH of
the 11 pencil eigenspaces. STRONG certificate
(`scripts/certify_q6_antipode_grading_modp.py`): spectrum moments
reproduce multiplicities `[6,15,40,15,45,20,24,15,5,6,1]`,
`m(M1^{-1}A1)=0`, and `J1 = p(M1^{-1}A1)` as MATRICES modulo
ELEVEN ~2^20 primes (3 original + 8 extended), where `p` is the
EXPLICIT rational interpolant of `(lambda_i, s_i)` — all 11
eigenvalues are rational, so `p in Q[t]` has exact rational
coefficients (degree 10; `audits/Q6_J1_POLY_RATIONAL_COEFFS.json`).
The grading is therefore a polynomial in the Hodge operator
modulo every tested prime.

EXACT-Q status — CONFIRMED
(`scripts/certify_q6_J1_eigenspace_exact.py`, artifact
`audits/Q6_J1_EIGENSPACE_EXACT.json`, ~9 min): since (A1, M1) is a
symmetric positive-definite pencil it is diagonalizable, the 11
rational eigenvalues exhaust the spectrum (sum m_i = 192), and
`J1 = p(H)` over Q is EQUIVALENT to `J1|_{E_i} = s_i I` on each
`E_i = ker_Q(A1 - lambda_i M1)`.  Fraction-free Bareiss
elimination gives, for every sector: nullity = multiplicity,
kernel residual exactly 0, and `(J1 - s_i I) v = 0` on a full
Q-basis (`bad_vectors = 0` for all 11).  So `J1 = p(M1^{-1}A1)`
holds as a matrix identity over Q — the modular checks are now
a corroborating certificate, not the primary evidence.
Sign pattern for J1 (negative of the earlier G=P_e D gauge):
exact sectors alternate `-,+,-,+,-,+` (= `(-1)^k` on the weight-k
vertex image, matching T173's transported grading); coexact
sectors `+,-,+,-,+`.

Relation to T173: `J1` IS the signed edge antipode `A_1 = -P` of
[q6_edge_antipode.py](../scripts/q6_edge_antipode.py) already used
there; this card extends its grading from the six exact sectors to
all eleven eigenspaces and lifts it to a full complex chain map.

Lorentz/chirality status — now sharpened by a fermionic-side
check (`scripts/audit_q6_dirac_z2_gradings.py`, all residuals
exactly 0.0 on the 512-dim Clifford graph Dirac `D_Q6` of T149):

- THREE independent involutions anticommute with `D_Q6`:
  `P_v (x) I` (vertex antipode — the J0/J1 shadow),
  `G_v (x) I` (Hamming weight parity), and `I (x) Gamma_*`
  (spinor chirality). Their product `P_v G_v (x) I` COMMUTES
  with `D_Q6` (bosonic combination), and `[P_v, G_v]=0` because
  dim Q6 = 6 is even.
- Spin(6) lift candidate: the antipode `x -> -x` is `-I_6 in SO(6)`
  (det = +1, central), whose spin lift is the Clifford volume
  element ~`Gamma_*`. The natural lifted operator on sections is
  `U_R = P_v (x) Gamma_*`: it COMMUTES with `D_Q6` exactly
  (`[U_R,D]=0`, residual 0.0), `U_R^2 = I`, unitary — the
  expected behavior of a geometric isometry lifted to the spinor
  bundle (a Dirac symmetry, not an independent chirality).
  `G_v (x) Gamma_*` also commutes; `P_v G_v (x) Gamma_*`
  anticommutes (odd count of anticommuting factors).
- So the Z2 carried by `J1` has the correct algebraic role on
  BOTH sides: it COMMUTES with the Hodge/Laplacian operator
  `A1` on edge cochains (bosonic side) while its vertex shadow
  `P_v` ANTICOMMUTES with the Dirac operator `D_Q6` (fermionic
  side) — precisely the commutation pattern a chirality/parity
  factor must have.
- STILL OPEN: which factor of `C_RL = gamma^5 (x) tau_3` (T169)
  this Z2 is, and its relation to the sheet exchange `tau` of
  T148. The grading is weight parity, not yet spinor chirality
  `Gamma_*` itself — they are independent Z2's on the 512 space.
  The Lorentzian 6D->4D frame lift (T163/T169) is required to
  decide. Whether `J1` corresponds to `P_v`, `Gamma_*`, or the
  combined `U_R` on the spinorial side is the next precise
  question.

### Polynomial-coefficient analysis

Writing G_n = Σ_{j=0}^{10} c_j(n) A1^j (interpolation through the
11 eigenvalues), the ratios c_j(4)/c_j(3) ≈ 1.496 ≈ 3/2 are
uniform across all j, while c_j(3)/c_j(2) ≈ 2.1–2.4 (j-dependent).
Consistent with c_j(n) ≈ C_j · h(n) for a common scale h(n) plus
smaller j-dependent corrections — but three n-points cannot fix
h(n); n=5 needed. The monomial basis λ^j is ill-conditioned
(λ up to 24); future work should use a Newton/Chebyshev basis.

## 3b. Signed-lift relators — genuine representation on tested relations (upgraded)

`scripts/audit_q6_signed_rep_relations.py` checks the 11 signed
generator lifts R_g = P_g D_g associated with the generators of
Aut(Q6) = Z2^6 ⋊ S6. A first pass showed relator words have
identity permutation part with residual diagonal signs
stabilizing G_2 — consistent with but weaker than a genuine
representation. A DIRECT relator check (products of the signed
permutation matrices themselves, not the stabilizer condition)
then gave, for the tested relations:

- every generator satisfies R_g^2 = I EXACTLY (not merely ±I);
- braid words (s_i s_{i+1})^3 evaluate to I exactly;
- distant-swap and flip commutation words evaluate to I exactly;
- wreath comparisons f_i s_j = s_j f_{s_j(i)} hold EXACTLY
  (not only up to sign) in the computed gauge.

So there EXISTS a gauge choice of the signs D_g under which all
tested Coxeter/wreath relations hold as matrix identities —
the monomial lift is a genuine representation of Z2^6 ⋊ S6 on
the tested relations (the relations generate the group, so this
extends to all elements modulo verifying the remaining relation
set). Status: NUMERICALLY VERIFIED at ~1e-9; exact-arithmetic
certificate still OPEN. Caveat: overall sign per generator is a
gauge freedom; different gauges may shift relator residuals by
±1, but the exhibited gauge trivializes them.
The covariance solve determines each diagonal sign vector up to
an overall sign. A finite Z2 gauge solve on the six flip generators
chooses those global signs so that every wreath identity is exact.
The resulting 11 signed-permutation matrices have entries in
{-1,0,1}; their defining relations are multiplied and checked by
exact integer arithmetic: 51/51 Coxeter, involution and flip-
commutation relators, plus 30/30 wreath identities, all equal I
(or the required equal matrices) exactly. This certifies a genuine
monomial representation of Z2^6 ⋊ S6 on the 192-dimensional edge
space. The covariance equation with G_n is a separate numerical
claim. The selected diagonal sign vectors are emitted in the audit
JSON so the representation certificate is reproducible.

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

    max signed-conjugation error = 6.9e-14 (n=2), 1.1e-13 (n=3), 1.7e-13 (n=4).

The same test on `A1` itself passes at ~4e-14 for all generators.
Combined with the direct relator check of §3b (residuals = I in
the exhibited gauge), `G_n` commutes with each of the 11 signed
generator operators, which generate a genuine monomial copy of
Z2^6 ⋊ S6 on the tested relations. The precise current statement
is therefore: generator-wise signed covariance + genuine
monomial lift on tested relations + membership in the commutant
of that group. A commutant is not automatically a Bose–Mesner
algebra; orbital/Hadamard closure and association-scheme
regularity have not been established. Independently, the
observed relation `G_n=f_n(A1)` is a numerical spectral
statement.
    max signed-conjugation error = 6.9e-14 (n=2), 1.1e-13 (n=3), 1.7e-13 (n=4), 1.9e-13 (n=5).

The same test on `A1` itself passes at ~4e-14 for all generators.
The exact-integer relator check establishes a genuine monomial
representation of Z2^6 ⋊ S6. For n=2..5, the numerical covariance
audit gives R_g^T G_n R_g = G_n for every generator, so G_n is
NUMERICALLY in the commutant of that genuine representation.
A commutant is not automatically a Bose–Mesner algebra;
orbital/Hadamard closure and association-scheme regularity have
not been established. Independently, G_n=f_n(A1) is a numerical
spectral statement.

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
  uniformly smaller than exact-sector excess at n=3,4,5. The
  normalized sector fractions continue to drift through n=5; their
  limit and any asymptotic ratio remain OPEN.
- The signed-covariance result means any continuum interpretation
  must use the oriented (monodromy-aware) symmetry, not the
  unsigned permutation group — relevant for T176 sheet
  identification.
- NOT shown: an exact-arithmetic certificate for `f_n`; a closed
  form in n and λ; persistence for n≥5 or for the full complex with
- NOT shown: an exact-arithmetic certificate for the spectral polynomial
  `f_n`; a closed form in n and λ; persistence for n≥6 or for the full complex with
  3-cells; any
  physical two-sheet reading.

## 6. Reproduction

    python3 scripts/audit_q6_feec_energy_excess_spectra.py   # default n=2,3
    # n=4 is available through run(n_values=(4,)); substantially more expensive

Tests: `tests/test_q6_feec_energy_excess.py` — 6 tests covering
spectrum coverage (11 eigenspaces, dim sum 192), per-sector
isotropy, exact values at n=2, unsigned-Aut failure (expected),
signed covariance, and `[G_n,A1]` smallness.
