# T187 — Seed symmetry audit: the {0,1,2} signature is a property of the reps×signs bit structure, not of spatial orientation

**Status:** NUMERICALLY VERIFIED symmetry audit. The axial curvature dominance is **not** protected by any seed symmetry (|G_X| = 2), yet it survives **all 48 signed permutation matrices and all 15 generic SO(3) rotations** of the carrier: the three sign-bit planes `{01,02,12}` remain inside the dominant set in 63/63 embedding transforms. The signature is therefore carried by the **bit-level product structure of the vertex indexing** (sign bits vs rep bits), expressed through the shell geometry — not by any spatial axis direction.

Script `scripts/audit_q6_seed_symmetry.py`; data `audits/Q6_SEED_SYMMETRY.json`.

## 1. Bit-role map (verified)

The 6 vertex bits of `reconstruct_seed` split as:

- bits `{0,1,2}` = spatial sign flips (bit0→z, bit1→y, bit2→x);
- bits `{3,4,5}` = radial rep index (8 shells).

Consequently the 15 coordinate planes split into three classes:

| Plane class | Bit pairs | Plaquette content |
|---|---|---|
| sign–sign | `{01, 02, 12}` | **intra-shell** plaquettes (angular cube directions inside each of the 8 radial shells) |
| rep–rep | `{34, 35, 45}` | inter-shell plaquettes (fixed octant, 4 different shells) |
| mixed | `{03,…,15}` | two shells × two signs |

Polar caps `{0..7}` and `{56..63}` are rep indices 0 and 7 — the innermost `(ci³)` and outermost `(co³)` shells.

## 2. Experiment A — stabilizer of the seed

`G_X = {σ ∈ S₆ : X[σv] = P·X[v] for a signed permutation P ∈ B₃}` has **order 2**:

- identity;
- `perm = (1,0,2,4,3,5)` — swaps bit0↔bit1 (z↔y sign flips) **and** bit3↔bit4 (rep indices), induced by the spatial y↔z reflection.

**The {0,1,2} dominance is not symmetry-protected**: no nontrivial group element enforces it. Equally, its persistence cannot be dismissed as an artifact of an unbroken symmetry — there is essentially none.

## 3. Experiment B — hyperoctahedral transforms (48 elements)

All 48 signed permutation matrices `P ∈ B₃` applied to the carrier `X → X·Pᵀ`, full pipeline recomputed (coframes → `S_i` → SO(3) links → U(1) phases → covariant plaquette angles → `E_ab` → `R`):

- `R ∈ [0.567, 0.714]` (baseline 0.714);
- **{01,02,12} ⊆ dominant set in 48/48 transforms**;
- transforms with coherent sign patterns (`+++`/`---`) give the highest R; mixed sign patterns degrade R to ~0.57–0.66 but never destroy the core dominance.

## 4. Experiment C — generic SO(3) rotations (15 elements)

9 coordinate-plane rotations (π/6, π/4, π/3 about each axis plane) + 6 random quaternions:

- `R ∈ [0.527, 0.698]`;
- **{01,02,12} ⊆ dominant set in 15/15 rotations**;
- the dominant set is sometimes exactly `{01,02,12}` (7/15), sometimes a superset including 1–3 mixed planes — the core three never leave.

## 5. Interpretation

The dominance is invariant under the **full orthogonal group acting on the carrier**: no spatial isometry can move it to other bit-planes. Combined with T186 (invariant under all connection laws tested), the attribution is now three-level:

```
combinatorial Q6  ⊃  seed bit-structure (sign vs rep)  →  curvature lives on intra-shell plaquettes
```

The mechanism: sign-bit flips are *within-octant, within-shell* moves (small spatial steps at fixed rep), rep-bit flips are *inter-shell* jumps. The coframe/link geometry responds to this distance hierarchy, and the relative curvature concentrates on the small (intra-shell) plaquettes. Rotating `X` in R³ does not change which bit flips are "sign" vs "rep" — that split is a property of the **reps×signs enumeration** of the seed, i.e. of the combinatorial carrier, not of spatial orientation.

This sharpens the T186 caveat: the `{0,1,2}|{3,4,5}` split is not an `Aut(Q6)` invariant (S6 mixes axes), and T187 shows it is also not a spatial-axis property — it is a **bit-grading property of the seed indexing**, which is the honest level at which the statement lives.

## 6. Caveats

- `R` varies 0.53–0.71 across transforms and `mean_alpha` varies 0.48–0.62: the pipeline is **not exactly SO(3)-covariant** (eigenvector gauge conventions in `eigh`/`minimal_rotation` break exact conjugation), so part of the R spread is convention noise. The *dominance* is robust; the *magnitude* is not certified.
- The phases `φ_a(v)` are label functions and were held fixed under carrier rotation — consistent with T186's finding that the connection law is not the driver, but a fully covariant retest (phases transported with the geometry) remains open.
- "Intra-shell" is a statement about bit flips, verified through distances; a direct shell-by-shell curvature histogram is a natural T188 check.

## 7. Status for the dossier

| Question | Verdict |
|---|---|
| Is {0,1,2} symmetry-protected? | **No** — \|G_X\| = 2 |
| Does it survive all spatial isometries of the carrier? | **Yes** — 63/63 transforms |
| Is it an indexing artifact? | **No** — survives the full orthogonal group; it IS a bit-indexing property by construction |
| Level of the statement | Seed bit-structure (reps×signs) × coframe/link geometry |

## References

- `scripts/audit_q6_seed_symmetry.py`, `audits/Q6_SEED_SYMMETRY.json`
- T186 (connection-independence), T185 (axial signature), T184 (energy), T183 (covariant links), T181 (bit/coframe structure)
