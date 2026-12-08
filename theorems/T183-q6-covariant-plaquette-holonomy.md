# T183 — Covariant spinorial link reconstruction and Q6 plaquette holonomy

**Status:** NUMERICALLY VERIFIED with exact-structure certificates. Gauge covariance residuals ~1e-15; stabilizer independence ~1e-14; telescoping identity ~3e-14. This resolves the obstruction found in T182.

**Scope:** Reconstruction of the T181/T182 relative object as a bifocal transport `W_ij : F_j → F_i` with gauge law `G_i W_ij G_j†`, making plaquette traces genuine gauge invariants.

## 1. The fix

The T181 object `W_ij = U+_ij S_j (U-_ij)† S_i†` is a based *loop* at vertex `i` (endomorphism, law `G_i W G_i†`), so the face product could not telescope — exactly the failure measured in T182 experiment A.

Covariant reconstruction:

- sheet links `U^s_ij : F^s_j → F^s_i`, law `U → G_i U G_j†`;
- sheet-minus transport in the plus frame: `R_ij = S_i U-_ij S_j†`;
- plaquette holonomies `W_f^±` = ordered bifocal products, each transforming as `W_f → G_1 W_f G_1†`.

**Telescoping identity (verified):** `W_f^R = S_1 (U-_12 U-_23 U-_34 U-_41) S_1†`, so `Tr(W_f^R) = Tr` of the bare minus-sheet plaquette — *independent of the vertex section `S_i` by construction*.

## 2. Experimental results (`audits/Q6_COVARIANT_PLAQUETTE_HOLONOMY.json`)

| Test | Residual |
|---|---|
| Gauge SU(2) random, `Tr(W_f^+)` | `dtr2 ≤ 1.1e-15`, `dalpha ≤ 9e-15` |
| Gauge SU(2) random, `Tr(W_f^R)` | `dtr2 ≤ 2.6e-15`, `dalpha ≤ 4.4e-14` |
| Stabilizer SO(2) rotations at 16 polar sites | `dtr2 ≤ 3.7e-14`, `dalpha ≤ 6.3e-13` |
| Telescoping `Tr(W_f^R)` vs bare minus | `≤ 3.3e-14` |

**The T182 stabilizer sensitivity was an artifact of the non-covariant loop composition.** In the bifocal formulation, vertex frames are pure gauge for plaquette traces — the polar-cap `S_i` ambiguity does not propagate to observables.

## 3. Sheet curvature and relative curvature

- Sheet `+`: mean plaquette angle `alpha` = 0.438 rad, `Tr/2` mean 0.841.
- Sheet `−` in plus frame: statistically identical (mean 0.445 rad) — the sheets are near-conjugate, as designed.
- **Relative curvature** `|alpha_f^+ − alpha_f^R|`: mean **0.097 rad**, max 0.569 rad, `|ΔTr/2|` mean 0.040.
- Distribution: mean difference is *larger* on faces NOT touching degenerate vertices (0.120) than on touching ones (0.079) — the covariant relative curvature is **not polar-concentrated**; it is a diffuse SU(2) mismatch.

## 4. Consequences for the program

1. The T181 angle distribution (mean 1.17 rad) measured the *non-covariant loop object*; the covariant plaquette angles are ~0.44 rad — the correct benchmark for any PSU/Anti-Twin comparison.
2. `S_i` is now provably irrelevant for plaquette traces: the polar-cap frame degeneracy is a gauge artifact at this level, not a physical obstruction.
3. The relative curvature `Tr(W_f^+) − Tr(W_f^R)` is a well-defined, gauge-invariant, section-independent observable — candidate input for the two-sheet energy/defect analysis.
4. Open: whether `S_i` matters for *non-trace* observables (e.g. matrix elements of `W_f` in a fixed frame) or for the vertex-sector operators of T173–T177.

## References

- `scripts/audit_q6_covariant_plaquette_holonomy.py`, `audits/Q6_COVARIANT_PLAQUETTE_HOLONOMY.json`
- T182 (obstruction), T181 (S_i construction + polar degeneracy), T180 (abelian sector), T179 (`pi_1 = 1`)
