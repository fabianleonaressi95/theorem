# T188 — Jitterbug–Q6 bridge: the 15-plane partition, per-shell curvature, and the Q3×Q3 product structure

**Status:** NUMERICALLY VERIFIED decomposition + EXACT product-structure certificate. The relative-curvature energy splits as **71.4% intra-shell / 25.2% mixed / 3.4% inter-shell**, and the intra-shell part is **strongly shell-dependent** (extreme shells carry ~60%). The combinatorial substrate is exactly `Q6 = Q3_sign □ Q3_rep`, each factor with `Aut = Oh` (order 48) — the octahedral symmetry group of the Jitterbug polyhedra. The Jitterbug *kinematic* identification remains conjectural.

Script `scripts/audit_q6_jitterbug_bridge.py`; data `audits/Q6_JITTERBUG_BRIDGE.json`.

## 1. Bit grading → plane partition

T187 established bits `{0,1,2}` = sign flips (angular, intra-shell) and `{3,4,5}` = rep index (radial, inter-shell). The 15 coordinate planes therefore partition as `15 = 3 + 9 + 3`:

- `F_ss = {01,02,12}` — intra-shell plaquettes (all 4 vertices share one rep index);
- `F_sr` — 9 mixed planes;
- `F_rr = {34,35,45}` — inter-shell plaquettes.

## 2. Experiment A — class energies

Relative plaquette energy `Σ a_f²` (T183 covariant angles, T180 phases):

| Class | Energy | Share |
|---|---|---|
| `ss` (intra-shell) | 99.11 | **71.4%** |
| `sr` (mixed) | 35.06 | 25.2% |
| `rr` (inter-shell) | 4.71 | **3.4%** |

The rep–rep sector is nearly dark: plaquettes built purely from radial transitions carry almost no relative curvature. The angular sector dominates by a factor ~21 over the radial sector.

## 3. Experiment B — curvature per shell

Each of the 8 rep shells contains 8 vertices forming a cube → exactly 6 intra-shell faces. Per-shell energy:

| shell k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| E_k | 18.2 | 4.5 | 6.6 | 4.4 | 11.6 | 12.2 | **24.0** | 17.6 |
| share | 18.4% | 4.6% | 6.6% | 4.5% | 11.7% | 12.3% | **24.2%** | 17.8% |

**The angular curvature is NOT uniform across shells.** It concentrates at the extremes: shells 0, 6, 7 carry ~60% of `E_ss`; the middle shells 1–3 carry ~16% combined. Shell 0 = innermost `(ci³)` (polar cap `{0..7}`), shell 7 = outermost `(co³)` (polar cap `{56..63}`) — both confirmed special — but shell 6 is the single largest contributor, so the profile is U-shaped with an outer-shell asymmetry, not a symmetric two-cap picture.

For inter-shell faces, rep-pair energies vary by ~10×: pairs `(1,3)`, `(2,3)`, `(4,5)`, `(4,6)` dominate; pairs touching shell 3 are weakest — the radial sector has its own (much smaller) structure.

## 4. Experiment C — the product structure (exact)

Vertex `v = (s, r)` with `s = v & 7` (sign bits), `r = v >> 3` (rep bits). Verified:

- Q6 edges split into **96 sign-edges + 96 rep-edges**; every edge is a single-bit flip (xor ∈ {1,2,4,8,16,32}); degree uniformly 6.
- The adjacency spectrum of `A_sign + A_rep` **matches the Q3×Q3 product spectrum exactly** (eigenvalues `{0,±2,±4,±6}` with product multiplicities).
- Hence `Q6 ≅ Q3_sign □ Q3_rep` as graphs — the 6-cube is literally the Cartesian product of two 3-cubes under this bit split.
- `Aut(Q3) = Z₂ wr S₃`, order **48 = |Oh|** — the full octahedral group, i.e. the symmetry group of the cuboctahedron/icosahedron/octahedron that the Jitterbug transformation cycles through.
- Shell adjacency: the 8 shells form a **Q3** (cube of configurations); each adjacent shell pair is joined by exactly **8 parallel edges** (one per sign configuration). Intra-shell: each shell is itself a **Q3**.

## 5. The Jitterbug correspondence — what is established vs conjectural

| Jitterbug concept | Q6–RGS object | Status |
|---|---|---|
| Configuration index (which polyhedron) | rep index r ∈ {0..7} — the shell | structural |
| Angular orientation within a configuration | sign index s ∈ {0..7} | structural |
| Configuration graph | Q3_rep (cube, 8 nodes, 12 edges × multiplicity 8) | **proved** |
| Internal DOF per configuration | Q3_sign (cube) | **proved** |
| Symmetry group | Oh (order 48) per factor | **proved** |
| "Curvature lives in angular sector" | 71.4% ss vs 3.4% rr | **measured** |
| Identification of the 8 shells with the 8 jitterbug configurations / the O→I→C→S→RC sequence | — | **OPEN** |

The honest statement: Q6 carries a *canonical* angular/radial factorization whose factors each have the full octahedral symmetry of the Jitterbug polyhedra, and the relative curvature overwhelmingly inhabits the angular factor while concentrating at extreme shells. This is a structural resonance, not yet a kinematic equivalence — no map between shell index and jitterbug configuration parameter has been constructed or tested.

## 6. Consequence for the PSU reading

The measured split supports the proposed dichotomy — *angular sector ↔ internal dynamics, radial sector ↔ transitions between configurations* — at the level of curvature energetics: the connection's relative curvature measures resistance to **angular** deformation, while inter-configuration (rep) plaquettes are nearly flat. Whether the radial sector's residual 3.4% + its own internal hierarchy (shell-3 weakness) encodes the "transition" dynamics is the natural next question.

## 7. Caveats

- `E_ss` dominance was already known as `R≈0.71`; the new content is the **3-class partition** (rr ≈ 3.4% — much darker than the 9 mixed planes' 25%) and the **per-shell profile**.
- The per-shell energies use the same covariant `a_f` as T183–T187; convention noise under carrier rotation (T187 caveat) applies to absolute values, not to the ss/sr/rr classification.
- The Q3×Q3 factorization is a *combinatorial* fact about the hypercube; its promotion to a *geometric* jitterbug correspondence requires the missing shell↔configuration map.

## References

- `scripts/audit_q6_jitterbug_bridge.py`, `audits/Q6_JITTERBUG_BRIDGE.json`
- T187 (bit-grading robustness), T186 (connection independence), T154/T170 (Jitterbug corpus), T183 (covariant angles)
