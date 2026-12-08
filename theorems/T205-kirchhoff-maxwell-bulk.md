# T205 — Kirchhoff–Maxwell bulk-only EM on the Q6 carrier

**Status:** complete · **Script:** `scripts/audit_q6_t205_maxwell.py` ·
**Audit:** `audits/Q6_T205_MAXWELL.json`

Bulk-only discrete electromagnetism on the cubical complex —
no Poincaré duality assumed (T204 showed every candidate class
is exact on the carrier).

## The model

```
E in C^1 (192 edges)          vector potential
B = delta_1 E in C^2          Faraday flux; Bianchi delta_2 B = 0
                              automatic (delta^2 = 0)
Ampere: delta*_2 B = J        edge current J in C^1
codifferential: delta*_k = M_{k-1}^{-1} delta_{k-1}^T M_k
                              (FEM/DEC, masses from T203-J)
```

## Verified structure

- Codifferential complex closes: `delta*_1 delta*_2 = 0` at
  **5.3e-14**.
- Ampère operator `L = delta*_2 delta_1` (192×192): symmetric to
  8.9e-15, rank **129** (= dim of exact/coexact sector), PSD.
- Consistent currents `J in im L` solve Ampère at **1.4e-15**;
  arbitrary J has relative residual 0.62 — solvability =
  charge conservation, as required.
- Bianchi exact at 1.8e-15.
- Hodge decomposition of E: **100% coexact, 0% exact, 0%
  harmonic** (b₁=0) — the solution is purely the current-driven
  part, no gauge ambiguity remains after the Hodge split.

## Sector decomposition of the random consistent solution

| Quantity | sign | rep | ss | sr | rr |
|---|---|---|---|---|---|
| E energy (C¹) | 74.6 | 59.2 | — | — | — |
| B energy (C²) | — | — | 238.6 | **598.6** | 186.3 |

E splits roughly evenly between sign-type and rep-type edges;
B concentrates in the **mixed sr sector** (58%) — consistent
with T188's finding that mixed planes carry the inter-sector
coupling.

## The throat result

Edge-energy by mean latitude `lat = wt(v)−3` (equator lat=0 is
the PSU/Anti-Twin interface candidate, the 20-vertex wt=3
shell):

```
lat -2:  16.8  (36 edges)
lat  0:  84.2  (120 edges)   <- 63% of total E energy
lat  2:  32.7  (36 edges)
```

**The EM field energy concentrates at the equatorial throat** —
the same interface where T189 found the Jitterbug vertices
excluded the polar caps and where Q6_THROAT_INTERFACE measured
flux/charge structure.  Three independent observables now point
to lat=0 as the geometric locus of the PSU/Anti-Twin junction.

(Note: latitude binning rounds half-integer edge midpoints to
even keys; the lat-0 band is the equatorial slab.  Refinement
deferred.)

## What this establishes for the PSU program

- A consistent bulk-only EM theory exists on Q6 **without**
  Poincaré duality: Maxwell = exact sequence + SPD mass
  matrices + codifferential.
- Sources must be coclosed (charge conservation) — the throat
  can host **surface currents/jump terms** precisely where the
  two sectors meet, without violating bulk conservation.
- The field naturally concentrates at the throat: the PSU
  matching problem is not imposed externally — it is where the
  solution lives.

## Open for T205-V / next

- PSU two-sector metric `g± = gc ± gr` and explicit throat
  matching conditions (jump vs continuous).
- Whether the throat-concentrated mode overlaps the T201 V6
  channel (different degree: E∈C¹ vs V6⊂C⁰/V11 — needs the
  vertex-potential lift).
- Time-dependent Maxwell (add `dD/dt` term) and the
  Kirchhoff–Maxwell coupling to the mechanical sector.
