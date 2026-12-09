# T201 — Kernel–Mixed Identification: the two 49s resolved

Question (user's point 2): is the 49-dimensional `ker d_3` of
T198 *the same space* as the 49-dimensional mixed rep×sign
sector V11 of T196?  Answer: **no — but they share exactly one
irreducible constituent of dimension 6**, detected only after
fixing three subtle bugs.  Script:
`scripts/audit_q6_kernel_mixed.py`; data:
`audits/Q6_KERNEL_MIXED.json`.

## 0. Three corrections that made the answer possible

1. **Contrast normalisation bug (also affected T200).**  The
   sector basis used `v[0] = -1/7`, which is not a contrast
   (sum 6/7 ≠ 0).  Fixed to `δ_k − δ_0`.  T200 sector spectra
   corrected to exact integers {2..6} / {4..12} — the ×2
   stiffness result survives and is now exact.
2. **B3 ≠ carrier symmetry.**  Of the 48 isometries of the point
   set X (T199), only **16 preserve the Hamming-1 edges**.  The
   combinatorial cube's symmetry group is larger: the wreath
   product `G = (B3×B3)⋊Z2` of order **4608** acting on the
   6-bit hexagram labels (low 3 bits = sign, high 3 = rep).
3. **Signed cell permutations.**  `ker d_3` is a rep on
   *oriented* 3-chains: cube automorphisms act with signs
   `sgn(π|_S)·Π(−1)^{ε_{π(a)}}`.  With unsigned perms the
   characters were non-integer; with the correct signs every
   character is integral and `D_3 P_g Q = 0` to 1e-15 on all
   4608 elements.

## 1. The decisive computation

`dim Hom_G(V11, ker d_3)` via the character inner product over
all 4608 elements:

| Twist | Hom-dim |
|---|---|
| trivial | **0** |
| det₆ | 0 |
| swap parity | 0 |
| **perm-sign of the 6-bit permutation** | **1.0** |
| det₆×swap | 1.0 (same character on G) |

So `ker d_3 ≇ V11`, but

```
ker d_3  ≅  (V11 ⊗ sgn)_isotypic piece  — they share exactly
            ONE irreducible constituent, multiplicity 1.
```

## 2. Explicit intertwiner: rank exactly 6

Averaging `T = (1/|G|) Σ_g sgn(g) ρ_K(g) J ρ_V(g)⁻¹` over random
J (verified equivariant to 1e-16) gives a map V11 → ker d_3 of
**rank exactly 6** (six equal singular values 0.1456, rest 0).

Interpretation: V11 and ker d3 each contain one copy of a common
**6-dimensional irreducible** (twisted by the permutation-parity
character); the remaining 43 dimensions on each side are
different irreps.  The coincidence `dim ker d_3 = 49 = dim V11`
is thus *not* an identification of spaces — it is the equality
of two different 49-dim permutation modules that happen to
share a single 6-dim constituent.

## 3. Verdict on the user's decisive test

The proposed correspondence **fails as stated** — ker d3 is not
"precisely the mixed sector".  But the failure is informative:

- topology (ker d3 = im d4, bulk boundaries), chirality (V11,
  79% of χ), and spectrum (×2 Dirichlet stiffness) are **three
  distinct phenomena that share one 6-dimensional symmetry
  channel**;
- the shared constituent is odd under permutation parity —
  consistent with T196's χ being a *pseudoscalar*: the only
  common structure between bulk kernel and mixed sector is
  parity-odd;
- for the EM program this means: do NOT identify the 49-sector
  with ker d3; use the 6-dim shared irrep as the natural
  coupling channel if one is needed.

## 4. Status of the five structural points

| Point | Status |
|---|---|
| 1. Complexes | T197 + T197-PD done |
| 2. Hodge | T197 + T198 done |
| 3. Lefschetz | T197-PD + T198: not formulable on carrier |
| 4. 1+7+7+49 vs symmetries | T199 done (B3=48 on X; ANOVA sectors invariant, not isotypic) |
| 5. Positivity | T200 done, corrected spectra |
| kernel–mixed link | **T201: shared 6-dim irrep only** |

## 5. Verification dossier (T201-V, commit follow-up)

User-requested independent checks, script
`scripts/audit_q6_t201_verify.py`, data
`audits/Q6_T201_VERIFICATION.json`,
`audits/Q6_T201_characters.npz` (chi_V11, chi_ker, sgn6 on all
4608 elements), `audits/Q6_T201_intertwiner.npy`.

1. **Sign character is a homomorphism**: 0 violations on 400
   random compositions of G (verified via the vertex-permutation
   lookup).  The `perm6_sign` twist is a genuine 1-dim rep.
2. **Intertwiner**: rank exactly 6 (six equal singular values
   0.1456451, remaining 43 zero), image in ker d3 to 2.7e-16,
   equivariance under sgn-twisted action to ~1e-16.
3. **Isotypic decompositions under G0 = B3xB3** (order 2304,
   irreps = outer products of B3 = S4xZ2 irreps, character table
   from T199): both spaces decompose into multiplicity-free
   sums of 9 (V11) and 14 (ker) distinct G0-irreps, dims
   checking to 49 each.  Untwisted, the two lists have **empty
   intersection** — consistent with Hom = 0; the common
   constituent exists only after the sgn6 twist.
4. **T200 spectra certification**: sector Dirichlet eigenvalues
   are exact integers (2..6 single-factor, 4..12 mixed) — they
   are eigenvalues of integer matrices with integer minimal
   polynomials dividing x(x-2)(x-4)(x-6)... ; reported as
   numerical eigenvalues recognised as integers to <1e-12.
