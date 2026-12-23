# T276-F — Arithmetic module: Eisenstein / Dirichlet / Dedekind / DH,
GL(3,2)–Fano certificate, special functions at the golden ratio

Status: **PASS_T276F_ARITHMETIC_MODULE**
Audit: `scripts/audits/t276f_arithmetic_module.py`
Data: `research/T276F_ARITHMETIC_MODULE.json`
Tests: `tests/test_t276f_arithmetic_module.py`

Autonomous arithmetic layer requested for the GAP–special-functions
program (issue #1620 follow-up). Two groups are kept strictly distinct
throughout: G = GL(3,2)² (order 28224, Q6 permutation module) and 2I
(order 120, binary icosahedral); they are linked only through
representation theory, never conflated.

## Step 1 — Period-7 f₃ recovered (EXACT_CERTIFICATE)

Delegates to the T276-D0.1 certificate: α, coefficient vector, additive
DFT in Q(ζ₄₂), Gauss sums, root number — all exact, see
`research/T276D0_CONSOLIDATION.json`.

## Step 2 — Additive vs multiplicative characters (EXACT_CERTIFICATE)

The additive characters of Z/7Z (7 Fourier modes) and the six
multiplicative Dirichlet characters of F₇ˣ ≅ C₆ are tabulated
separately; warning recorded that the DH coefficient vector lives on
the multiplicative side while the trigram/Fano indexing is additive —
the two are bridged only inside Gauss sums.

## Step 3 — Eisenstein integers (EXACT + PROVED-classical CITED)

- N(a+bω) = a² − ab + b²; N(2−ω) = 7.
- 7 ≡ 1 mod 3 ⇒ 7 splits: 7 = (2−ω)(2−ω̄).
- Units mod (2−ω) give F₇ˣ = C₆; Dirichlet characters pull back to
  Eisenstein units.
- h(Q(√−3)) = 1 via Minkowski bound (PROVED classical).

## Step 4 — GL(3,2) on Fano points: corrected certificate

(EXACT_CERTIFICATE, finite enumeration over F₂/F₇.)

Via the Singer coordinatization λ(Aᵏv₀) = k ∈ F₇ (A = multiplication
by X in F₂[X]/(X³+X+1) ≅ F₈):

- All 168 elements of GL(3,2) induce distinct permutations of the seven
  **nonzero** trigrams: order 168, transitive, **2-transitive** on
  ordered pairs (orbit size 42) — the exceptional degree-7 action of
  PGL(3,2) ≅ PSL(2,7) (cosets of S₄).
- The Singer element A acts as the translation x ↦ x+1.
- Exactly **21** induced permutations are affine x ↦ aᵏx + b
  (a ∈ {1,2,4}, the cube subgroup): the Frobenius normalizer of the
  Singer translations. The full AGL(1,7) of order 42 is NOT contained
  in the image.

**Correction recorded**: the repo doc's bijection "8 trigrams ≅
P¹(F₇)" is set-level only. The zero trigram is fixed by every linear
map, so the induced action on P¹(F₇) fixes ∞ and is the intransitive
1+7 action — it is NOT the 2-transitive PSL(2,7) action on the
projective line. The correct group-theoretic statement is the
degree-7 Fano action above.

## Step 5 — Dedekind zeta / L-functions (CITED)

ζ_{Q(√5)}(s) = ζ(s)L(s,χ₅); K = Q(ζ₇) degree 6 with real subfield
Q(ζ₇+ζ₇⁻¹). Recorded as PROVED-classical; not finitely computable here.
The three "eta" functions are kept distinct: Dedekind modular
η(τ) = q^{1/24}∏(1−qⁿ), Dirichlet η_D(s) = (1−2^{1−s})ζ(s), and
Dirichlet beta β(s).

## Step 6 — GAP module arithmetic consistency (CITED)

Q6 permutation module 64 = 4 + 60, 60 = 8·3 + 4·9; the four 3-dim
factors T_L, T_L*, T_R, T_R* each with multiplicity two; W₃₆ ≅ U_L ⊠
U_R via rank-36 intertwiner. Dims re-verified arithmetically; the GAP
session itself is user-run and CITED.

## Step 7 — Davenport–Heilbronn cubic forms (CITED)

Binary cubic forms, cubic-field counting, discriminants: recorded as
CITED — the classical DH theory is not re-derived; the link to our
mod-7 character work is flagged as OPEN.

## Step 8 — Special functions at the golden ratio (NUMERIC_CERTIFICATE)

Identities are classical (PROVED); the audit cross-checks them
numerically at dps = 120:

- ψ(1−z) − ψ(z) = π cot(πz) at z = 1/3 (and the golden points).
- π cot(π√5/2) = 1/ε − 2 Σ ζ(2n)ε^{2n−1}, ε = (√5−1)/2: agreement to
  ~1e-112 with 60 terms (tail < ε¹¹⁹ ~ 1e-111).
- Digamma at 1/Φ, Dirichlet beta β(2) = π²/12-type golden identities,
  η_D(2) = π²/12 verified; η_D ≠ Dedekind η distinction recorded.

## Epistemic summary

| step | label |
|------|-------|
| 1 f₃ | EXACT_CERTIFICATE (delegated to D0.1) |
| 2 Fourier separation | EXACT_CERTIFICATE |
| 3 Eisenstein | EXACT + PROVED-classical CITED |
| 4 GL(3,2)–Fano | EXACT_CERTIFICATE (new; P¹(F₇) subtlety corrected) |
| 5 Dedekind/L | CITED / PROVED-classical |
| 6 GAP module | CITED (user-run GAP; dims re-verified) |
| 7 DH cubic forms | CITED |
| 8 special functions | NUMERIC_CERTIFICATE cross-checks of classical identities |

## Reproduction

```
PYTHONPATH=. python3 scripts/audits/t276f_arithmetic_module.py \
    --output research/T276F_ARITHMETIC_MODULE.json
PYTHONPATH=. python3 -m unittest tests.test_t276f_arithmetic_module -v
```
