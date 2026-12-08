# T189 — Jitterbug configuration path on the Q6 carrier: embedding exists, no kinematic resonance, sector complementarity

**Status:** NUMERICALLY VERIFIED embedding experiment with a **negative kinematic result** and one sharp structural observation. The Stachel/HEUREKA path M_O(t) embeds into the Q6 carrier via ICP+Hungarian assignment (rms ≈ 0.16–0.23), producing 9 distinct matched vertex sets along the path — but the cuboctahedron (t=1/2) and icosahedral (golden-ratio) configurations are **not** preferred, and the jitterbug edges land in exactly the sector complementary to where the curvature lives.

Script `scripts/audit_q6_jitterbug_path.py`; data `audits/Q6_JITTERBUG_PATH.json`.

## 1. Setup

- Jitterbug path: `reconstruct(t)` from `audit_vesica_jitterbug_stachel_reconstruction.py` — 8 equilateral triangular panels on octahedron edges, 12 shared joints, cuboctahedron at t=1/2, icosahedral positions at t=(3−√5)/2 and (√5−1)/2.
- Q6 carrier: the RGS seed `X` embeds 64 vertices in R³. For each t, ICP (12 iterations: Hungarian assignment ↔ Kabsch similarity refit) matches the 12 jitterbug joints to 12 distinct Q6 vertices.
- Graph: Q6 = bit-flip hypercube; BFS all-pairs distances; canonical geodesics for closed walks.
- Holonomy: bifocal SU(2) links `R_ij = S_i U⁻_ij S_j†` (T183) and U(1) phase sums, around the 8 jitterbug triangles closed by Q6 geodesics.

## 2. Results

### Embedding quality

- rms distance 0.159–0.228 across t ∈ [0.15, 0.85]; **best at the path endpoints** (near-octahedral limits), worst near t≈0.4/0.6.
- **No resonance at special configurations**: cuboctahedron rms = 0.181, icosahedral rms = 0.211 — the carrier does *not* fit the named polyhedra better than generic t. The M_O symmetry t↔1−t is exactly reproduced (rms(t) = rms(1−t)).
- Assignment stability: 11.1/12 vertices retained between adjacent t; **9 distinct matched sets** total, with 3-vertex flips concentrated near t ≈ 0.32–0.42 and 0.58–0.70.

### Shell occupancy — the caps are excluded

Matched vertices occupy **only shells 1–6** (`v >> 3`): shells {1,2,3} ×44, {4,5,6} ×72 assignments. **Shells 0 and 7 — the polar caps `(ci³)`/`(co³)` that carry the frame degeneracy, curvature-kernel structure and antipodal obstruction — never host a jitterbug vertex.**

### Sector complementarity — the sharp result

The 24 jitterbug edges, classified by the Q6 bit-pair of their matched endpoints (696 edge instances over 29 t values):

| Class | Count | Share |
|---|---|---|
| direct Q6 edge | 100 | 14% |
| distance-2, **ss** sector | **0** | **0%** |
| distance-2, sr sector | 208 | 30% |
| distance-2, rr sector | 50 | 7% |
| distance ≥3 | 338 | 49% |

**No jitterbug edge ever lands on an intra-shell (ss) plaquette diagonal** — the sector that carries 71.4% of the relative curvature (T188). The polyhedron's edges live in the mixed/radial sectors and at graph distance ≥3, i.e. they are *long-range* objects in Q6, while the curvature is an *intra-shell angular* phenomenon. The two structures occupy complementary sectors of the same carrier.

### Holonomy along jitterbug triangles

For each of the 8 faces, the matched triple is closed by canonical Q6 geodesics:

- U(1) phase sums |θ| ≈ 0.15–0.22 (mean over faces, varies with t);
- SU(2) holonomy angle α: mean ≈ 0.79–0.83 rad, **max ≈ 2.8 rad** — large, near-maximal non-abelian holonomy on some triangles;
- non-abelian norm ≈ 0.44–0.54 — the walks enclose genuinely non-abelian curvature.

The connection *does* measure a large holonomy around the jitterbug loops — but this varies smoothly with t and shows no feature at the special configurations.

## 3. Interpretation

- **The bridge survives at the symmetry level, not the kinematic level.** Q6 = Q3×Q3 with Oh symmetry (T188) remains the correct structural statement; the jitterbug path does not select preferred Q6 configurations.
- **Sector complementarity is the new structural fact**: jitterbug edges avoid ss entirely while curvature concentrates there. If the angular sector is "internal dynamics" (T188 reading), the jitterbug edges behave like *radial/transition* objects — consistent with the polyhedron's edges connecting different spatial regions rather than deforming within a shell.
- **Polar-cap exclusion is consistent**: the 16 degenerate-frame vertices are exactly where a smooth extrinsic matching *cannot* go — the coframe singularity repels the embedding. Another appearance of the coordinated polar pattern.
- The large SU(2) walk holonomy (~2.8 rad max) shows the connection is sensitive to the jitterbug loops; whether it carries configuration-change information requires a two-configuration *difference* observable, not single-t holonomy — that is T190 territory together with the (R,T) Cartan pair.

## 4. Caveats

- The embedding is **extrinsic** (position matching in R³ via the carrier X); a different carrier normalization or a per-t rotation gauge could shift assignments. The t↔1−t symmetry and sector-zero results are robust to this (they persist across all 9 distinct assignments), but the specific vertex sets are convention-dependent.
- Geodesic closure of triangles is canonical but arbitrary; different shortest-path choices change walk holonomy at the ~edge level.
- "No resonance" is a statement about *this* carrier and *this* similarity gauge; it does not exclude a resonance under a different embedding principle (e.g., matching in shape space rather than position space).

## 5. Status for the dossier

| Question | Verdict |
|---|---|
| Does M_O(t) embed in Q6? | **Yes** — stable ICP assignment, rms ≈ 0.2 |
| Are special configurations preferred? | **No** — cuboctahedron/icosahedron not distinguished |
| Do jitterbug edges use the curvature sector? | **No** — 0% ss; complementary sectors |
| Does the connection see the loops? | **Yes** — SU(2) α up to ~2.8 rad |
| Kinematic Jitterbug↔Q6 equivalence | **Not supported** — remains structural only |

## References

- `scripts/audit_q6_jitterbug_path.py`, `audits/Q6_JITTERBUG_PATH.json`
- `scripts/audit_vesica_jitterbug_stachel_reconstruction.py` (M_O path), T188 (Q3×Q3, sector energies), T183 (bifocal links), T187 (bit grading)
