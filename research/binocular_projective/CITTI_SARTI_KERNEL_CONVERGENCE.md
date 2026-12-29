# Citti–Sarti FP kernel: grid refinement and domain sensitivity

**Status: NUMERIC audit implemented; numerical outcome not yet certified.**

## Purpose

The two-point relative-SE(2) kernel is only useful as a computational object if its finite-difference approximation is stable under grid refinement and insensitive to the artificial spatial boundary. This audit therefore separates two experiments.

## 1. Fixed-domain grid refinement

At fixed half-width 3, final time 0.06, and source regularization widths sigma_xy=0.18 and sigma_theta=0.22, the script computes:
- 25 x 25 x 20;
- 33 x 33 x 28;
- 45 x 45 x 40.

Each solution uses its own monotone time-step bound. Adjacent solutions are interpolated onto the coarser solution's cell-centred x,y,theta lattice. The script reports absolute and relative L1/L2 differences and the L2 difference of low-order moments (mass, first spatial moments, first angular harmonics, and second spatial radial moment).

The purpose is not to force an expected rate. We require the observed differences to decrease consistently before describing the sequence as convergent. Because the reference lattice is the coarser member of each adjacent pair, the reported norms are diagnostics and must be interpreted alongside the interpolation error.

## 2. Domain sensitivity

A second experiment compares half-width 3 with 33 spatial cells against half-width 4 with 45 cells, keeping final time, angular grid, and source widths fixed. The spatial steps are close but not identical. Both densities are sampled on the same interior physical lattice [-2.5,2.5]^2 x S1. The script reports interior L1/L2/max differences, moment difference, mass, and boundary-cell occupancy.

This is deliberately labelled a sensitivity diagnostic: the spatial mesh widths are matched approximately, not exactly, so the experiment is not a pure domain-limit proof.

## 3. Reproduction

    python scripts/audits/citti_sarti_se2_convergence_audit.py --json
    pytest -q tests/test_citti_sarti_se2_convergence_audit.py

Tests verify the common-grid comparator on identical data, finite/nonnegative interpolation, and the presence of nonnegative relative error metrics. They do not assert that the physical refinement sequence converges.

## 4. Interpretation rules

- Mass conservation and nonnegativity are necessary numerical checks, not convergence evidence.
- A decreasing L1/L2/moment discrepancy across refinements is evidence consistent with convergence, not a theorem.
- A small domain-sensitivity discrepancy is meaningful only together with low boundary occupancy.
- If errors stagnate or grow, the kernel must not be used as a quantitatively validated binocular cortical score.
- The calculation remains a finite-time regularized transition density, not an exact Green function.
- The orientation coordinate remains 2pi-periodic. The theta~theta+pi quotient is a separate source-convention question.

## 5. Next decision gate

Only if the refinement sequence is stable and the domain sensitivity is acceptably small should the next module evaluate monocular kernels at the two camera lifts. Binocular compatibility remains a separate factor and must be compared against a monocular baseline.
