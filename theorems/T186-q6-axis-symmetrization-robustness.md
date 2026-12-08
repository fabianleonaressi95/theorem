# T186 — Axis-symmetrization falsification test: the {0,1,2} signature is geometric

**Status:** NUMERICALLY VERIFIED falsification experiment. Case **A** of the T185 hypotheses confirmed: the axial curvature concentration survives symmetrization, permutation, and randomization — it is a property of the spatial geometry (RGS seed + coframe + SO(3) links + `S_i`), not of the U(1) phase law.

Script `scripts/audit_q6_axis_symmetrized.py`; data `audits/Q6_AXIS_SYMMETRIZED.json`. Metric `R = (E_01+E_02+E_12)/Σ_{a<b}E_ab` on relative plaquette energy `Σ a_f²`, all other conventions frozen.

## 1. Results

| Connection family | R |
|---|---|
| T180 structured (baseline) | **0.714** |
| T180 under 7 axis permutations | 0.693 – 0.719 |
| S6-symmetrized `A sin(ω(|v|+1))`, 5 variants | 0.724 – 0.772 |
| iid uniform `±0.13`, 8 seeds | **0.734 ± 0.010** (range 0.719–0.747) |

## 2. Interpretation

- **Permutations barely move R** (±0.02): the `(a+1)` axis-asymmetry of the T180 phase law contributes negligibly — the feared bias is not the driver.
- **Symmetrized and random connections give equal or higher R**: the dominance is not produced by the structured law at all; it is *amplified* slightly by it (T180 R=0.714 sits at the low end of the random range).
- **The signature is geometric**: the SO(3) minimal-rotation links and coframe frames `S_i` derive from the RGS seed embedding `X`, whose hexagram structure distinguishes the `{0,1,2}` coordinate planes — exactly the planes containing the polar-cap subcubes `{0..7}` and `{56..63}`.

This upgrades the T185 observation from "possibly connection bias" to a **robust geometric invariant of the Q6 embedding**: ~70% of relative SU(2) curvature energy concentrates on 3 of 15 coordinate planes for *any* U(1) phase connection tested.

## 3. Caveats

- The geometric input still includes the coframe `S_i` with its polar degeneracy; whether the dominance survives a different `S_i` section is the T182/T183-resolved question — for plaquette *traces* it is section-independent, so R is well-defined.
- R measures energy *share*, not absolute curvature; random connections have similar mean `alpha` (~0.53 vs T180 0.57) so the comparison is fair.
- Whether `{0,1,2}` vs `{3,4,5}` reflects a true `Z2` grading of the seed or an artifact of the rep/sign enumeration order in `reconstruct_seed` deserves a check against the vertex-sector theorem (T173) — the Hamming sectors are basis-free, but the *axis split* {0,1,2}|{3,4,5} is not an `Aut(Q6)` invariant (S6 mixes all axes), so it must come from the seed embedding `X`, i.e. from the RGS/Kirchhoff carrier geometry, not from the cubical combinatorics alone.

## 4. Status for the dossier

| Hypothesis | Verdict |
|---|---|
| A — geometric origin | **SUPPORTED** (survives all controls) |
| B — connection-dependent representation | Rejected for the dominance itself; phase law modulates magnitude ~5% |
| C — phase-law artifact | **Falsified** |

## References

- `scripts/audit_q6_axis_symmetrized.py`, `audits/Q6_AXIS_SYMMETRIZED.json`
- T185 (axial signature discovery), T184 (energy), T183 (covariant links)
