# T208 — PSU-Adapted Discrete Hodge Duality for Q6

Script: `scripts/audit_q6_t208_psu_hodge.py`
Data: `audits/Q6_T208_HODGE.json`

## 1. Dual complex

Barycentric dual cells of cubical faces are **not cubical** —
we use the algebraic Poincaré dual `C_k^* = C^{6-k}` with
`d*_k = coboundary transpose`.  Coboundary squared verified
exactly: `max |delta_{k+1} delta_k| = 0` all k.  Chain
identities hold.

## 2. Geometric map Q6 -> Ellis slice (ANSATZ, stated)

`q6_to_ellis(v)`:
- `l(v) = (popcount(v)-3)/3 * r0` — reproduces the Q6 equator:
  7 l-levels, **exactly 20 vertices at l=0** (verified).
- `(theta,phi)` from sign bits `s=v&7` as cube vertex
  `(±1,±1,±1)/sqrt(3)` projected to S^2.

The earlier rep-bits->l product ansatz FAILED (4 levels,
all l<=0, 8 throat vertices) — recorded as rejected.

Caveat: pullback of the Ellis metric to I^6 is degenerate
(rank<=3, same obstruction as T203-J).  PSU metric is used
ONLY at the throat interface; bulk cell volumes use the
T203-J product mass matrices.

## 3. DEC star — NEGATIVE, honest

`star_k = M_{6-k}^{-1} P_k`, `P_k(sigma,tau)=int W_sigma^W_tau`
computed exactly (`zeta/64` on complementary axis sets).

```
double-star: NOT an involution in any degree k=0..5
(k=6 trivially +I).  star^2 spectrum {0,1}-like,
|star^2 - I| in [0.75, 1.5].
```

Same obstruction as T207-V localized precisely: **Whitney
forms are d-compatible but not star-compatible** — the
Whitney subspace is not star-closed, so no combinatorial
star pulls back through W.  This is now confirmed by TWO
independent constructions (degenerate permutation star AND
mass-matrix DEC star).  A valid star requires a circumcentric
dual mesh or a genuinely different carrier.

## 4. Codifferential/Laplacian — PASS

FEM codifferential `delta* = M^{-1} delta^T M`:
adjointness exact (err <= 2.5e-16), Laplacian symmetric
(err ~1e-14), min eigenvalue >= 12 (positive, no harmonic
modes — consistent with acyclicity of I^6 carrier).

## 5. Throat interface + relative class — PASS

Wall = 90 cross faces; relative dims rel1=96, rel2=165.

- `H^2(K, K_- u K_0) = 91` (exact rank)
- `rank[delta1rel | alpha_W] = 75 > 74` — alpha_W
  **nontrivial by rank certificate** (both sides symmetric)
- Wall is NOT a relative cycle (leak 120 on non-A edges)
- Period functional norm 4.118 vs continuum 4 pi r0^2 = 21.24
  — nonzero but **not geometrically normalized** (needs F map)

Distinction preserved: (a) nonzero functional YES;
(b) actual relative cycle NO (wall leaks); (c) normalized
period OPEN.

## 6. V6 through star — NO CLAIM

`star_3(chan_cochain)` norm ~7.5e-18 vs channel 2e-3 —
annihilated again.  BUT the star failed the involution test,
so this is inconclusive, not a theorem.  Degree note:
alpha_W is H^2, star_3(chan) is C^3 — incompatible degrees;
throat overlap tested only against the 3-dim functional w
(flux ~4e-17, trivially zero since star output is exact).
**No V6->H^2 coupling claimed.**

## 7. Missing data (exact)

1. Barycentric dual mesh of the cubical complex (not cubical
   cells) — DEC star needs it.
2. Non-degenerate metric on I^6 whose pullback gives cell
   volumes — PSU metric is rank-3 on the image.
3. Geometric map F: S^2 -> |K| for period normalization.

## Verdict

T208 establishes: dual complex exact, codifferential/Hodge
Laplacian rigorous and positive, throat relative class
rank-certified, geometric map ansatz found (7 l-levels,
20 throat vertices).  The DEC star remains obstructed —
Whitney forms are provably not star-closed.  The missing
structure is a circumcentric dual or PSU-side metric that
lifts the rank-3 pullback.
