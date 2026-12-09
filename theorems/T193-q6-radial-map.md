# T193 — Shell-to-radial map on Q6: rep index is combinatorial, radius is metric

**Status:** audit complete (`scripts/audit_q6_radial_map.py` →
`audits/Q6_RADIAL_MAP.json`). Builds the discrete radial coordinate
l_k = f(k) **data-driven**, without assuming rep index = radial
distance.  The central finding is that the two assumptions must be
separated: the rep index is a *combinatorial* (hexagram/sign)
grading, while the metric radius |X| induces a *different* radial
order.

## 1. The metric radius is not monotone in rep index

Per-shell radius r_k = |X[v]| (all 8 vertices of shell k share the
rep norm; within-shell spread is exactly 0):

| k | r_k | radius rank |
|---|-----|-------------|
| 0 | 0.829 | 0 (innermost) |
| 7 | 1.649 | 1 |
| 4,5,6 | 2.022 | 2–4 |
| 1,2,3 | 2.185 | 5–7 (outermost) |

True radial order: **{0} < {7} < {4,5,6} < {1,2,3}** — four radial
levels, degenerate within each rep family.

**Consequence:** the "polar caps" {rep 0, rep 7} are the two
*innermost* radial shells, not opposite poles of a sphere.  The
combinatorial antipode (rep index extremes) and the metric
antipode (radius extremes) do not coincide: rep 1–3 are the actual
outermost sites, and the Jitterbug vertices (T189) occupying shells
1–6 sit at radii 1.65–2.19, i.e. *outside* both caps.

The rep index therefore functions as a **hexagram grading**
(ci³ → large_1 → large_2 → co³), not a radial coordinate.  Any
l = f(k) must be built from the metric data, not from k.

## 2. Per-shell observable profiles

| k | r | int. holonomy | int. E_T | incident E_T | aniso √λ | λ_max |
|---|---|--------------|----------|--------------|----------|-------|
| 0 | 0.83 | 2.094 (2π/3) | 10.3 | 119.1 | 1.000 | 0.229 |
| 1–3 | 2.19 | **1.154** | **73.8** | 149.8–161.5 | 3.137 | 2.272 |
| 4–6 | 2.02 | 2.094 (2π/3) | 20.2 | 182.1–274.5 | 3.948 | 3.625 |
| 7 | 1.65 | 2.094 (2π/3) | 32.5 | 111.5 | 1.000 | 0.906 |

Three independent observations:

- **Interior curvature is not uniform**: the large_1 family
  (k=1,2,3) carries mean ss holonomy 1.154 rad — suppressed relative
  to the 2π/3 value of every other shell.  The exact-2π/3 cap
  quantization of T190 is a property of shells {0,4,5,6,7}, not of
  all shells.
- **Interior torsion peaks in large_1** (73.8 vs 10–33 elsewhere);
  **incident torsion peaks at shell 4** (274.5), i.e. at the
  large_1|large_2 index boundary.
- **Anisotropy and susceptibility peak together at shell 4**
  (√ratio 3.948, λ_max 3.625) — the same shell where incident
  torsion is maximal.

## 3. The throat is not a point — the criteria separate

Candidate throat locators disagree:

| criterion | location |
|---|---|
| index midpoint | boundary rep3\|rep4 (large_1\|large_2) |
| min interior holonomy | shells 1–3 (large_1 family) |
| max incident E_T | shell 4 |
| max anisotropy | shell 4 |
| min radius | shell 0 |
| max radius | shell 1 |

The index midpoint 3|4 coincides with the torsion/anisotropy peak
(shell 4 side) and with the prolate→oblate transition of T192 —
but the curvature minimum sits one family *inside* large_1, and the
metric radius extremes are at the caps.  **Curvature minimum,
torsion maximum, anisotropy maximum, and metric center are four
different loci.**  Per the T193 mandate ("do not force the minimum
of curvature, maximum of torsion, and center of l to coincide"),
their separation is itself the result: the carrier has a
*transition region* (large_1 → large_2 boundary, rep index 3|4)
that is not a single throat shell.

Adjacent-rep transition faces exist only for pairs
{(0,1), (2,3), (4,5), (6,7)} — the rep adjacency is not a path
graph; faces connect non-adjacent reps too, consistent with the
hexagram (not chain) combinatorics.

## 4. The l → −l test

Mirror k ↦ 7−k:

- caps (0↔7): Δholonomy = 0 **exactly**, Δaniso = 0 exactly,
  ΔE_T = −22.2, Δradius = −0.82 — curvature and isotropy dual,
  torsion and radius broken.  This is the T191/T192 selective
  duality restated in radial language.
- families (1↔6, 2↔5, 3↔4): systematic offsets in all channels
  (Δholonomy ∓0.94, ΔE_T ±53.7, Δaniso ±0.81) — no approximate
  symmetry.

## 5. Status

- Rep index = combinatorial grading; metric radius = four levels
  {0}<{7}<{4,5,6}<{1,2,3}.  **Established.**
- No single throat: transition region at rep index 3|4 with
  separated curvature/torsion/aniso/radius loci.  **Established.**
- PSU/AT identification: the two caps are the inner core pair,
  radially adjacent (r = 0.83, 1.65) — not antipodal in any metric
  sense.  Any PSU↔Anti-Twin reading must use the *combinatorial*
  duality (rep-index mirror), not a radial one.  **Flagged.**
- Shell↔l coordinate l_k: monotone in *radius rank*, but radius
  ranks are degenerate within families — l is a 4-level coordinate
  with rep-index refinement inside levels.  Explicit l assignment
  deferred pending the PSU/AT physical interpretation.
