# T202 — Q6 Cup Product: the skeleton algebra is trivial

**Status:** complete · **Script:** `scripts/audit_q6_cup_product.py` ·
**Audit:** `audits/Q6_CUP_PRODUCT.json`

## Question

Following T201 (the two 49-spaces share exactly one twisted
6-dimensional constituent), does the Q6 carrier support a
nontrivial multiplicative (cup-product) structure in which that
channel could appear?

## Construction (no presumption)

The cubical cochain complex of the 6-cube is the tensor product
of six interval complexes, `C*(I^6) = (x)^6 C*(I)`.  With interval
rules `v0^v0=v0, v0^v1=v1^v0=0, v1^v1=v1, v0^e=e, v1^e=e^v0=0,
e^v1=e, e^e=0` and Koszul signs, the cup product is the sparse
exact formula of `cup_terms` (each result cell receives one term
per p-subset of its free axes).

**Verification:** Leibniz `d(a^b) = da^b + (-1)^|a| a^db` holds to
`3.6e-15` on random cochains — the product is a genuine DGA
structure and descends to cohomology.

(An earlier Alexander–Whitney front/back-face attempt failed
Leibniz at O(1); cubical AW requires orientation signs that the
unoriented cell basis does not carry.  The tensor-product
construction is canonical and sign-consistent by design.)

## Result: the 2-skeleton cup algebra is trivial

Exact ranks give the skeleton Betti numbers

```
b0 = 1,   b1 = 0,   b2 = 111        (Euler: 64-192+240 = 112 ✓)
```

* `H^1 = 0` → **there are no non-unit 1-classes**, so every cup
  product `H^p x H^q -> H^{p+q}` with `p,q >= 1` vanishes for
  degree reasons.
* `H^2 ^ H^2 -> 0` since the skeleton has no 4-cells.
* Structural confirmation: for any `a,b in ker d1`,
  `d2(a^b) = da^b - a^db = 0` in the **full** complex, so
  `a^b in ker d2 = im d1` (the ambient cube is contractible,
  `H^2 = 0`).  Numerically, random `ker d1` pairs cup into
  `im d1` at residual `2.8e-15` — every product is already exact.

**The cup algebra of `K^(2)` is the trivial algebra** `R . 1 +
H^2` with `H^2` a 111-dimensional square-zero ideal.

## Consequence for the T201 channel

The six-dimensional common constituent of T201 **cannot appear
as a cup-product constituent on the skeleton** — there is no
multiplication to carry it.  This is a *negative* result that
sharpens the picture:

| Structure | Status |
|---|---|
| Cup product on skeleton cohomology | trivial (b1=0) |
| Multiplicative structure on ker d3 / V11 | must come from the bulk |

Candidate replacements for the missing algebra:

1. **Relative cohomology** `H*(I^6, dI^6)` — Lefschetz dual to
   homology, where `ker d3` lives; cup products there are
   genuinely nontrivial.
2. **Intersection/homology pairing** on `ker d3` — a
   middle-dimensional pairing, the natural analogue of a
   cup product for the 49-dimensional kernel.
3. **Bulk-boundary pairing** of T198 — `H_2(skeleton) ≅
   H_3(relative)`, potentially multiplicative.

## Verdict

T202 answers step 6 of the prescribed sequence negatively but
informatively: the multiplicative structure of the Q6 program is
not on the carrier skeleton — it is a **bulk phenomenon**,
consistent with the T197-PD conclusion that the skeleton is not
a manifold and T198's bulk-boundary isomorphism.
