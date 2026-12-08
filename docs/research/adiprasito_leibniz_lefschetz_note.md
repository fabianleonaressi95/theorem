# Note for Adiprasito — Leibniz, hexagram complexes, and a combinatorial Lefschetz question

*Draft research note, December 2026 program. All computational
claims below are backed by audited scripts and exact certificates
in this repository (see traceability section).*

## 1. The object

Let `Q6 = T x T` where `T` is an 8-element trigram set
(`|Q6| = 64`).  The carrier is the 2-skeleton `K^(2)` of the
cubical complex `I^6 = I^3 x I^3` (cubical product structure,
signs Koszul).  Function space decomposes as

    R^64 = V00 + V10 + V01 + V11,   V11 ~ V7 x V7  (49 modes).

The symmetry group is `G0 = B3 x B3` (order 4608, extended by
sector reflection), acting as signed permutations within each
trigram factor.

## 2. What is proved (exact, checkable)

- **Leibniz is realized, not analogized.**  The tensor-product
  cubical DGA satisfies `d = d1 x I + (-1)^deg I x d2` with
  Koszul signs; Leibniz holds to 3.6e-15 (T202).  This is a
  genuine differential graded algebra on `C*(Q6)`, not a
  metaphor.
- **Cup algebra is trivial.**  Skeleton Betti `(1,0,111)`;
  `H^2` is square-zero (T202).  Standard Lefschetz on `K^(2)`
  is therefore impossible — proved, not assumed.
- **The full cubical complex is a 6-ball** — contractible,
  absolute cohomology trivial.  Any Lefschetz structure must
  live on a *relative or extended* complex.
- **A nontrivial relative class exists.**  For the throat triad
  `(K; K-, K0, K+)` with `K0` = 20 isolated equatorial vertices:
  `H^2(K, K- u K0) = 91`, and the wall class `alpha_W` is
  nontrivial **over Q**: `rank_Q D = 74`,
  `rank_Q [D | alpha_W] = 75`, with `alpha_W` a pivot column
  of the rational canonical form (T210, exact certificate).
- **A distinguished 6-dimensional channel.**  The mixed-sector
  representation `V11` contains a unique 6-dimensional
  constituent after the `sgn_6` twist (T201).  Its singular
  gap is ~5e-15 — an *exactly isolated* subspace, consistent
  with symmetry determination.  Its equatorial vertex shadow
  has rank 5 with five identical singular values (T206-W6).
- **Geometric realization.**  Under the sector decomposition
  `R^6 = E_par + E_perp`, all 20 throat vertices project onto
  a round S^2 in `E_par` (T209).  The PSU throat geometries
  (Ellis `R(l)=sqrt(l^2+r0^2)`, Kerr-like Morris–Thorne) have
  a regular minimal throat whose area class generates
  `H^2(R x S^2) = Z` (T206).

## 3. The precise question

> Can the tensor-product structure of the hexagram complex
> `T x T`, together with its `1+7+7+49` decomposition and its
> Leibniz-compatible cubical differential, be extended to a
> combinatorial Lefschetz structure?  In particular: does there
> exist a natural degree-2 class `omega` and an operator
> `L(alpha) = omega cup alpha` on an appropriate full or
> relative complex such that `L^{n-k}: H^k -> H^{2n-k}` is an
> isomorphism in the relevant range — and does the
> six-dimensional channel play a distinguished role in it?

Three levels must be kept separate:

1. **Analogy**: `T x T` has a Leibniz rule — true, proved.
2. **Structure**: a DGA on `C*(Q6)` exists — true, proved.
3. **Theorem**: a Lefschetz `sl2`-action or hard Lefschetz
   property on some `(K, A)` pair — **open**, and this is the
   question.

## 4. What we know blocks the naive version

- `K^(2)` has `H^2` square-zero; `omega cup omega = 0`.
- The cubic intersection form on `C^3` has rank 20 but is
  *isotropic* on `ker d3` (T204) — no nondegenerate pairing
  on the channel's own space.
- The standard symplectic class is exact on `K` (T204).
- The full complex is contractible — relative groups are
  essential, e.g. `H^2(K, K-uK0) = 91`.

## 5. Why it is still plausible

- The obstruction is *relative*, not absolute: the throat
  class `alpha_W` is nonzero over Q and lives exactly where
  the two sides of the complex meet.  A Lefschetz operator on
  the triad `(K; K-, K0, K+)` is not excluded by any proved
  vanishing.
- The channel `V6` is exactly isolated and equatorially
  concentrated (rank-5 shadow on `S^2`) — it is the unique
  candidate for a "distinguished" role, though no coupling
  to `H^2(K,A)` has been proved (all coboundary/star probes
  vanish for structural reasons: `ker d3 = im d4` is the
  kernel of the bulk-boundary isomorphism).
- The Whitney realization `W: C^k -> Omega^k(I^6)` is
  de Rham-exact (T203) — the combinatorial DGA embeds in a
  genuine differential algebra, so a continuous Lefschetz
  class could descend if a compatible star/dual structure
  is found.  The Whitney forms are *not* star-closed
  (T207/T208), so the missing piece is a dual cellulation or
  a PSU-induced metric — localized, not mysterious.

## 6. Suggested attack order

1. Relative Lefschetz on the triad: seek `omega in H^2(K,A)`
   (e.g. a multiple of `[alpha_W]`) and compute
   `L: H^1(K,A) -> H^3(K,A)` ranks on the *full* cubical
   complex (cells through dimension 6 are already implemented).
2. `sl2`-action: search for `f, e, h` on `H*(K,A)` extending
   `L` — the group `G0` symmetry gives strong constraints.
3. Characterize `V6` via the `G0 = B3 x B3` character table:
   prove it is the unique mixed-sector constituent with the
   `sgn_6` twist.
4. Only then: coupling `P: V6 -> H^q(K,A)` with certified
   equivariance.

## Traceability

| Claim | Artifact |
|---|---|
| Leibniz DGA, Koszul signs | `theorems/T202-q6-cup-product.md` |
| Skeleton `(1,0,111)`, square-zero H2 | same |
| Whitney de Rham exact | `theorems/T203-q6-whitney-forms.md` |
| Cubic form isotropic on ker d3 | `theorems/T204-lefschetz-existence-audit.md` |
| V6 unique 6-dim, sgn6 twist | `theorems/T201-*` + `audits/Q6_T201_*` |
| Throat triad, `H^2=91` | `theorems/T206-w-throat-triad-relative-cohomology.md` |
| `alpha_W` exact over Q | `theorems/T210-exact-relative-certificate.md`, `audits/Q6_T210_EXACT.json` |
| Throat projects to S2 in E_par | `theorems/T209-q6-cut-project-psu.md` |
| PSU throat geometries | `theorems/T206-psu-throat-matching.md` |
| Whitney not star-closed | `theorems/T208-psu-hodge-duality.md` |
