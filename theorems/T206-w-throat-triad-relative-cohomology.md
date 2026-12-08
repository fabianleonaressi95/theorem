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
