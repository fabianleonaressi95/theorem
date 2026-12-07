# T177 — FEEC Energy Excess is Sector-Isotropic (Full Eigenspaces)

Status: NUMERICALLY VERIFIED (exact-arithmetic certificate NOT yet
run; eigenvalue degeneracies observed to ~1e-15, values at n=2 match
simple rationals exactly in float).

Resolves the open question left by the "two triplets" discussion:
the refinement energy excess `G_n` of the FEEC prolongation does NOT
concentrate on the numerically selected 3+3 modes — it is uniform on
the FULL Hodge eigenspaces.

## 1. Setup

Coarse complex: Q6 2-skeleton at refinement n=1 (64 vertices,
192 edges, 240 faces). Fine complex: standard n-by-n face
subdivision at n = 2, 3. Prolongations `P0, P1, P2` from
`scripts/audit_q6_feec_commuting_prolongation.py` (integer-scaled
by n^2; actual FEEC prolongations `I_k = P_k / n^2`).

Codifferentials `delta_X = M_{0,X}^{-1} d_{0,X}^T M_{1,X}` built
from the stratified Whitney masses `assemble_l2_masses` — NOT the
flat-cube `G^{otimes 6}` convention (see T173 §1 distinction note).

Commutation defect and excess Gramian on the 192-dim coarse edge
space:

    R_n   = delta_f I_1 - I_0 delta_c        (fine verts x 192)
    G_n   = R_n^T M_{0,f} R_n                (192 x 192, SPD-ish)
    B_S   = E_S^T G_n E_S                    per eigenspace S

`E_S` = M1-orthonormal edge eigenvectors of the Hodge operator `A1`
at `lambda = 12/7` (exact sector, dim 6) and `lambda = 24/13`
(coexact sector, dim 15) — the FULL eigenspaces certified by T173.

## 2. Results

### n = 2 (fine complex 496/1344/960 cells)

| Sector | dim | B_n eigenvalues | Trace |
|---|---|---|---|
| exact 12/7 | 6 | all = 243/140 ≈ 1.7357142857 | 10.4142857 |
| coexact 24/13 | 15 | all ≈ 0 (max ~6.8e-16) | ~3.2e-15 |

Cross-block `||E_ex^T G_n E_co||_F = 6.6e-14` ≈ 0.
`||G_n||_F = 39.50`.

### n = 3 (fine complex 1408/3456/2160 cells)

| Sector | dim | B_n eigenvalues | Trace |
|---|---|---|---|
| exact 12/7 | 6 | all ≈ 30480/10507 ≈ 2.9009231941 | 17.4055392 |
| coexact 24/13 | 15 | all ≈ 240/1729 ≈ 0.1388085599 | 2.0821284 |

Cross-block `||E_ex^T G_n E_co||_F = 1.05e-13` ≈ 0.
`||G_n||_F = 97.78`.

## 3. Findings

1. **Sector isotropy**: within each full eigenspace, all eigenvalues
   of `B_n` coincide to ~1e-15 at both refinements. The energy excess
   is a *scalar per sector*, not a directional anisotropy. The
   "two triplets" of the earlier numerical study were sampling
   artifacts; there is no 3+3 structure in `G_n`.

2. **Sector discrimination**: exact vs coexact respond differently.
   At n=2 the coexact excess vanishes identically (to machine
   precision on all 15 directions); at n=3 it is uniformly nonzero
   but ~21x smaller than the exact-sector value. The ratio
   `B_ex/B_co` drops from `inf` (n=2) to ~20.9 (n=3) — consistent
   with both sectors converging, exact faster/slower TBD at n=4.

3. **Decoupling**: cross-sector Frobenius norm stays at 1e-13/1e-14
   — the excess respects the Hodge sector decomposition to numerical
   precision. Consistent with `G_n` being built from `d`, `delta`,
   masses and prolongations that all respect the decomposition.

## 4. What this does and does not show

- DOES: localize the anisotropy question — it is sector-level, not
  mode-level. The Vesica/"two-sheet" identification cannot come from
  `G_n` direction-selectivity (there is none within sectors).
- DOES NOT: prove the two sheets exist, identify PSU vs Anti-Twin
  with exact vs coexact, or connect `G_n` to continuum curvature.
  Sector-isotropy is a property of THIS discretization's prolongation
  defect; whether it persists under other prolongations or on the
  full complex (3-cells) is open.
- The scalar-per-sector structure suggests `B_n|_{V_k} = b_k(n) I`
  may hold on ALL seven T173 sectors `V_k`, not just the two lowest
  eigenspaces — testable extension (compute `B` on the remaining
  five sectors: harmonic-free, dims 15/20/15/6/1).

## 5. Reproduction

    python3 scripts/audit_q6_feec_energy_excess_spectra.py
    # n=2: ~5 s;  n=3 adds ~20 s

Test: `tests/test_q6_feec_energy_excess.py` (n=2 regression only).
