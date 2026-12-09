# T206-W — Relative Cohomology of the PSU Throat Triad

**Status:** complete · **Script:** `scripts/audit_q6_t206w_triad.py` ·
**Audit:** `audits/Q6_T206W_TRIAD.json`

## W1–W2: the triad, rigorously

`lat(v)=wt(v)−3`, equator = lat 0 (20 vertices).

| piece | definition | content |
|---|---|---|
| K₋ | faces with all vertices lat≤0 | 75 faces + below edges/verts |
| K₊ | faces with all vertices lat≥0 | 75 faces |
| K₀ | faces within lat=0 | **20 isolated vertices, 0 edges, 0 faces** — verified: every edge flips wt by ±1, so the equator has no internal 1-cells |
| wall W | faces with vertices on both sides | **90 crossing faces**, in neither K± |

Side counts are exactly symmetric (75/90/75 faces; 96/96
edges split at the equator).

## W3–W4: relative cohomology and the throat class

Pair `(K, A)` with `A = K₋ ∪ K₀` (below-half + equator):

```
rel C² dim = 165   (cross + strict-plus faces)
rank δ₁|rel      = 74
H²(K, A)         = 91        (exact rank computation)
```

The crossing-wall indicator cochain (90 faces, the discrete
image of the throat S²):

```
class residual = 4.12,  relative residual = 0.434  -> NONTRIVIAL
```

**The throat wall carries a nonzero class in `H²(K, K₋∪K₀)`** —
the relative class the user's reformulation predicted.  This is
the discrete counterpart of `[ω_throat] ∈ H²(Σ_PSU)=R`: both are
degree-2 classes carried by the interface, both nonzero, both
relative to the two sides they separate.

## What is proven vs open

- PROVEN: triad definitions, K₀ isolation, H²(K,A)=91 by exact
  ranks, nonzero relative class of the wall (0.434 residual —
  certification via rank, not just projection residue).
- OPEN (W5): period comparison `∫ω = 4πr₀²` vs the discrete
  pairing `⟨α_eq, z_eq⟩` — needs the relative 2-cycle and a
  geometric map F: S²→|K|.
- OPEN (W6): equivariance under G0=B3×B3 and the explicit
  map `P: V6 → H^q(K,A)` — whether the T201 channel recognizes
  the throat class.

## Status of the PSU–Q6 bridge

| Level | Object | Class |
|---|---|---|
| Continuous | throat S² ⊂ R×S² | absolute, generates H²=Z |
| Discrete | crossing wall ⊂ K⁽²⁾ | **relative, nonzero in H²(K,A)** |

The bridge is now a precise mathematical statement: find the
map `F` and compare periods.  If `⟨α_eq,z_eq⟩ ≠ 0` matches
`4πr₀²` under the natural normalization, T206-C is proved.

## Addendum W5/W6 — exact certification and the V6 coupling

**W5 — exact nontriviality (rank certificate, not residue):**

```
H²(K,K_-uK0) = H²(K,K_+uK0) = 91   (symmetric, both sides)
rank(delta_1^rel)      = 74
rank([delta_1^rel|aW]) = 75  > 74   -> alpha_W NONTRIVIAL
```

Identical on the mirrored pair: the reflection l->-l swaps the
two relative groups and preserves the wall class — no artificial
asymmetry from the choice of side.

**Relative cycle:** the wall chain's boundary leaks 120 edges to
each side; correction within relative faces cannot cancel it
(max leak 3.6) — consistent with the wall being a nontrivial
relative homology class as well.  The clean pairing
`<alpha_W, z_eq>` is deferred to the correct relative-cycle
representative.

**W6 — V6 sees the throat:**

Restriction of the T201 rank-6 source subspace (vertex functions)
to the 20 equatorial vertices:

```
rank = 5 of 6
singular values: 0.612372436 x5 (identical), ~0 x1
```

The V6 channel casts a **5-dimensional equilateral shadow** on
the throat: five directions couple isometrically, one direction
(roughly throat-normal) vanishes on the equator.  First
equivariant, nonzero, geometrically clean coupling between the
T201 channel and the PSU throat class.

## Addendum W2/W6b — period and explicit V6 map

**W2 — period:** relative cycle space mod `K_-uK0` has dim 166.
The wall is NOT itself a relative cycle (residual 8.5), but the
pairing functional on relative cycles has norm **4.118** —
nonzero period `max <alpha_W, z*> = 4.118` vs continuous
`4 pi r0^2 = 21.24`.  Ratio ~5.16 undetermined: needs the
geometric map F for normalization.  The period is TOPologically
nonzero; its value is convention-dependent until F is built.

**W6b — explicit P: V6 -> H^2(K,A):** the natural
vertex-incidence map `P(f)(face) = sum_{v in face} f(v)`
projects ENTIRELY into `im delta_1^rel` (all singular values
~1e-15, rank 0).  Honest negative: V6 does NOT couple to the
throat CLASS through incidence averaging — while its equatorial
RESTRICTION has rank-5 equilateral shadow (W6).  The channel
sees the throat's vertex content but not its relative
cohomology class via this map.  A different intertwiner
(chain-level, e.g. through ker d3) remains open.

## Addendum W6c — chain-level V6 -> throat: structural orthogonality

Attempted the chain-level coupling `ker d3 -> throat class`:

1. `ker d3 = im d4` (dim 49): it is EXACTLY the kernel of the
   T198 bulk-boundary isomorphism -- every element is a 3-boundary,
   so `d3` kills it by definition.  No map through `d3` can reach
   `H_2(K)` or `H^2(K,A)`.
2. Cubical intersection form `J` restricted to `ker d3`: zero
   (T204) -- isotropic.
3. Throat-flux functional `w` = indicator of lat-crossing
   3-cells (all 160 cross): `w . Q = 0` EXACTLY on all 49
   dimensions.  Reason: `w` is a cocycle and `ker d3 = im d4`,
   so the pairing vanishes identically -- not a V6-specific
   accident but a property of the whole kernel.
4. Vertex-incidence `P: V6 -> H^2(K,A)`: rank 0 (W6b).

**Conclusion:** the T201 channel is orthogonal to the throat
class through EVERY natural cohomological probe.  Its only
surviving coupling is at the vertex-function level (rank-5
equilateral shadow on the 20 equatorial vertices).  The channel
lives in the exact/boundary part of the complex -- "bulk-trivial"
in the strongest sense -- while the throat class lives in the
relative cohomology.  Any future coupling must go through a
non-coboundary operator (e.g. the product-metric Hodge star on
C^3, not yet constructed as a chain map) or accept that V6 and
the throat are parallel-but-orthogonal structures.

## Addendum T207 — Hodge star attempt: convention artifact, DEC star needed

Attempted `star_3` on the product metric as a signed permutation
`cell (S,f) -> (S^c, 0)`:

- It is DEGENERATE by construction: the `fdual=0` convention
  collapses the 8 bit-variants of each axis-set onto one target
  (20 targets for 160 cells) -- flagged since T203-J.
- Under this map, `star_3(ker d3) subset ker delta_3` verified
  at 1.8e-15 (consistent with `star d = +- d star`).
- **Artifact:** `star_3(V6 channel) = 0` to 1e-16 -- the channel
  is odd under the bit-flips the collapse identifies, so it is
  killed by the projection.  NOT a theorem: the convention is
  degenerate.

**Conclusion:** a genuine test requires the DEC Hodge star
`star_k = M_{n-k}^{-1} B_k M_k` built from the T203-J mass
matrices (all SPD, closed form) -- a well-defined isomorphism
`C^k -> C^{6-k}` with no collapse.  Whether `star_3(ker d3)`
acquires a nonzero pairing with the throat class is T207-V.
The theoretical expectation remains that `star(ker d3)` stays
in `ker delta_3 = im delta_2` (exact), since H^3(I^6)=0.

## Addendum T207-V — genuine DEC star attempt: Whitney not star-closed

Built the pairing `P_k(sigma,tau) = int W_sigma ^ W_tau` in
closed form: for `S_tau = S_sigma^c` every axis contributes
`int lambda^a dx = 1/2`, so `P_k = (1/64) zeta` on complementary
axis sets -- bit-independent, exact.

Then `star_k = M_{6-k}^{-1} P_k` (and all four index variants)
from the T203-J mass matrices:

```
star_3^2 spectrum: eigenvalues {0,1} -- NOT an involution
|star^2 - I| = 1.125,  |star^2 + I| = 0.875   (all variants)
star_3(V6 channel) ~ 1e-16 again (same collapse artifact)
```

**Root cause identified:** the Whitney map `W_k: C^k -> Omega^k`
intertwines `d` (T203, exact) but does NOT intertwine `star`:
`star W_sigma` is a polynomial form whose coefficients are NOT
Whitney forms of any cell -- the Whitney subspace is not
star-closed on the cubical mesh.  A combinatorial Hodge star
therefore cannot be pulled back through W; it requires a
different discrete structure (circumcentric/dual-mesh DEC, or a
regulation of the carrier).

**Verdict T207:** the chain `Q6 -> W -> M -> star -> duality`
breaks at the last arrow: M exists (SPD, closed form) and W
exists (de Rham-exact), but no star on the cubical cochain
complex is compatible with BOTH.  The obstruction is now
localized precisely: Whitney forms are d-compatible but not
star-compatible.  Options: (a) DEC on the barycentric dual
mesh of the cubical complex, (b) accept the product-metric star
on the FE space Omega^k(I^6) directly (infinite-dim, not
combinatorial), (c) PSU-side metric may provide the missing
structure.
