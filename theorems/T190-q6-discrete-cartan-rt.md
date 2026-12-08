# T190 — Discrete Cartan (R,T) on Q6: curvature and torsion separate by sector; exact 2π/3 holonomy at both polar caps

**Status:** NUMERICALLY VERIFIED joint certificate. Using the canonical SO(3) discrete Cartan construction (`build_discrete_cartan`, gauge-covariant, audited), the 240 plaquettes split cleanly: **curvature concentrates in the ss (intra-shell/angular) sector while torsion concentrates in the sr (mixed) sector** — the Cartan pair realizes the disclination/dislocation separation by bit-grading. Both polar caps carry **exactly** `2π/3` holonomy on every intra-shell face: the PSU↔Anti-Twin duality is realized in curvature and broken in torsion.

Script `scripts/audit_q6_cartan_rt.py`; data `audits/Q6_CARTAN_RT.json`.

## 1. Conventions (unchanged from T184–T189 carrier)

- Coframe edge increment `θ_(g→h) = E_g (X_h − X_g)` in the source orthonormal frame;
- Connection `U_(g→h)` = minimal SO(3) radial rotation;
- Face torsion `T_f` = developed boundary closure defect (sum of parallel-transported edge covectors);
- Face curvature `H_f` = ordered link holonomy, angle `α_f = arccos((Tr H −1)/2)`;
- Sectors from T188: `ss={01,02,12}`, `sr`=9 mixed, `rr={34,35,45}`; shell `k = v>>3`.

## 2. The central result — (R,T) separates by sector

| Sector | n faces | E_T = Σ\|T_f\|² | share | mean holonomy α |
|---|---|---|---|---|
| ss | 48 | 324.7 | 24.2% | **1.742 rad** |
| sr | 144 | 994.3 | **74.1%** | 0.495 rad |
| rr | 48 | 23.1 | 1.7% | 0.121 rad |

- **Torsion**: sr carries 74% — the mixed sign×rep plaquettes are the dislocation sector.
- **Curvature**: ss mean holonomy 1.74 rad vs sr 0.49 vs rr 0.12 — a **14×** ss/sr ratio, consistent with the T188 SU(2) relative-energy result (71% ss) under a *different* connection: the angular curvature dominance is robust across SO(3) Cartan and SU(2) two-sheet constructions.
- Joint classification: **232 faces TH** (both nonzero), **8 faces T-only**, 0 H-only, 0 flat. The 8 pure-torsion faces are all `sr`, on rep pairs `{0,4}` and `{5,7}` — faces bridging the inner cap to the mid-shells and the outer cap inward: **pure-dislocation candidates concentrated at the cap boundaries**.

## 3. Per-shell structure — exact quantization at the caps

Intra-shell (ss) faces per rep shell k:

| shell | E_T | holonomy |
|---|---|---|
| 0 (PSU candidate, ci³) | 10.3 | **all 6 faces = 2π/3 exactly** |
| 1,2,3 | 73.83 each | 0.87–1.73 (mean 1.154) |
| 4,5,6 | 20.16 each | 0.24–3.02 (mean 2.094) |
| 7 (Anti-Twin candidate, co³) | 32.5 | **all 6 faces = 2π/3 exactly** |

- `2.0943951023931957 = 2π/3` to machine precision on **all 12 cap faces** — a quantized holonomy, not a coincidence of averaging.
- The rep families show exact degeneracies: shells {1,2,3} identical, {4,5,6} identical — the seed's rep permutation symmetry.
- **PSU↔Anti-Twin duality in curvature**: both caps have identical quantized holonomy 2π/3. In torsion they differ (E_T 10.3 vs 32.5) — the duality holds for the rotational sector and is broken for the translational one.

## 4. Throat and global exchange

- Faces straddling the rep≤3 / rep≥4 boundary (80 "throat" faces): mean holonomy **0.244** — curvature is suppressed at the carrier's middle, consistent with a throat-like region.
- Bit-complement map `v → v⊕63` (rep k→7−k, sign s→7−s): 120 complementary face pairs; reflection differences are **large** (⟨|ΔT²|⟩=7.5, max |ΔH|=2.16 rad) — the global PSU↔AT exchange is **not** a symmetry of the Cartan data, even though the caps share the same quantized curvature. The duality is local (caps), not global.

## 5. Interpretation for the defect picture

The measured separation gives a concrete discrete realization of the Cartan defect dictionary:

| Sector | Dominant observable | Defect reading |
|---|---|---|
| ss (angular) | curvature holonomy | disclinations — concentrated, quantized at caps |
| sr (mixed) | torsion closure defect | dislocations — diffuse, cap-boundary pure cases |
| rr (radial) | both small | near-flat transition sector |

The polar caps emerge as the two sectors with **identical quantized rotational holonomy but different translational content** — a candidate discrete image of PSU/Anti-Twin: same curvature charge, different torsion (dislocation) density.

## 6. Caveats

- The (R,T) here is the **SO(3) single-sheet** Cartan construction, not the SU(2) two-sheet relative curvature of T183–T186; both were measured and agree on the ss curvature dominance, but they are different connections.
- Torsion is a developed-loop closure defect on the 2-skeleton; its continuum Cartan limit is not established (inherited epistemic limit of `audit_q6_discrete_cartan`).
- The PSU/AT identification is a *candidate reading*: shell index ↔ radial coordinate l is not yet constructed; the complement map is not a carrier symmetry.
- The 49-dimensional mixed vertex sector (64=1+7+7+49) has not been resolved in this audit — it may organize the ss/sr coupling.

## References

- `scripts/audit_q6_cartan_rt.py`, `audits/Q6_CARTAN_RT.json`
- `scripts/audit_q6_discrete_cartan.py` (canonical (R,T) construction), T188 (sectors), T183–T186 (SU(2) curvature), T189 (cap exclusion)
