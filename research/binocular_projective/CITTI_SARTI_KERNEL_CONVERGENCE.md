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


## 7. Disentangled spatial, angular, and temporal refinement

The audit now includes three independent three-level sweeps in
`run_disentangled_refinement()`:

| Sweep | Varied parameter | Held fixed |
|---|---|---|
| Spatial | (N_x=N_y=25,33,45) | (N_\theta=28), domain, source widths, final time, (Delta t=0.002) |
| Angular | (N_\theta=20,28,40) | (N_x=N_y=33), domain, source widths, final time, (Delta t=0.002) |
| Temporal | (Delta t=0.006,0.003,0.0015) | (N_x=N_y=33), (N_\theta=28), domain, source widths, final time |

The solver accepts an optional `max_dt` and rejects values above its
explicit stability bound. The actual step is `final_time / nsteps`, so the
reported step is the one used by the integrator, not merely the requested cap.
Each sweep reports adjacent common-grid L1/L2 and moment differences,
mass errors, boundary-cell fractions, monotonicity flags, and a diagnostic
empirical L2 order estimated from the two adjacent differences and geometric
mean refinement ratio.

The former coupled three-grid experiment is retained as a historical
diagnostic. It is not substituted for the independent sweeps. The empirical
order is not a certified rate: interpolation, finite-box effects, and the
coarse reference lattice remain part of the measured discrepancy. A
non-monotone sweep is reported as such, not hidden or averaged away.

The focused test suite additionally checks that all three axes have three
levels and that the time-step stability guard rejects an unsafe cap.

## 6. Measured outcome (GitHub Actions run 52530266546)

The workflow completed successfully on commit
`309004bd65ccf95e067728d686b1e5154c9572fc`. The JSON output gives:

| Grid | dx | dtheta | dt | Mass |
|---|---:|---:|---:|---:|
| 25 x 25 x 20 | 0.240000 | 0.314159 | 0.012000 | 1.0000000000000002 |
| 33 x 33 x 28 | 0.181818 | 0.224399 | 0.007500 | 1.0000000000000002 |
| 45 x 45 x 40 | 0.133333 | 0.157080 | 0.004286 | 1.0000000000000002 |

Adjacent common-grid differences:

| Pair | L1 | L2 | Moment L2 |
|---|---:|---:|---:|
| 25 -> 33 | 0.1257489091 | 0.0930837452 | 0.0035609776 |
| 33 -> 45 | 0.0456081452 | 0.0394186575 | 0.0031806294 |

The second adjacent difference is smaller by about 63.7% in L1 and 57.7% in L2. The moment discrepancy decreases by about 10.7%, a much weaker improvement. The mass error is at most 2.22e-16. Boundary-cell mass fractions are 1.81e-26, 1.95e-26, and 7.45e-29, respectively.

Domain sensitivity (half-width 3 versus 4) gives interior common-lattice L1=0.0121119779, L2=0.0094827849, maximum pointwise difference=0.0240114243, and moment L2 difference=0.0002860100. Boundary-cell mass fractions are 1.95e-26 and 1.02e-53. Since the two spatial mesh widths differ slightly, this is not a pure domain-only limit.

**Interpretation:** the observed L1/L2 discrepancies decrease across the two available refinement steps, consistently with numerical stabilization. This is encouraging but is not yet a convergence demonstration: only three coupled resolutions are available, and spatial spacing, angular spacing, and time step all change together. The moment discrepancy decreases much less. No observed order, asymptotic rate, or continuum limit is certified. Next validation should separate spatial, angular, and temporal refinement (with the other discretization parameters held fixed), add at least one finer level, and quantify interpolation error.

## 7. Next decision gate

Only after separated spatial, angular, and temporal refinement checks are stable should the next module evaluate monocular kernels at the two camera lifts. Binocular compatibility remains a separate factor and must be compared against a monocular baseline.


## 8. Measured outcome: independent refinement sweeps (Actions run 52552699199)

**Workflow status: PASS** on commit
`b5898b9bf160b01f0bdfc6e55069390438f93189`. The three sweeps were run
independently with the other discretization parameters held fixed as specified
above. All three report monotone decreases in both adjacent common-grid L1 and
L2 discrepancies.

| Sweep | L2, level 1→2 | L2, level 2→3 | Moment L2, level 1→2 | Moment L2, level 2→3 | Diagnostic empirical L2 order |
|---|---:|---:|---:|---:|---:|
| Spatial (25→33→45) | 0.09685044 | 0.04189141 | 0.00408332 | 0.00343886 | 2.85167 |
| Angular (20→28→40) | 0.04350353 | 0.02453155 | 0.00032877 | 0.00014281 | 1.65299 |
| Temporal (dt caps 0.006→0.003→0.0015) | 0.01218062 | 0.00594141 | 0.00021808 | 0.00010858 | 1.03571 |

The reported empirical orders are diagnostics computed from only two adjacent
differences; they are not established asymptotic orders and must not be used
as formal convergence rates. In particular, the spatial value is not evidence
of a second- or third-order theorem.

Mass conservation is at floating-point precision in every sweep: the maximum
absolute mass errors are 2.22e-16 (spatial), 4.44e-16 (angular), and
2.22e-16 (temporal). Boundary-cell mass fractions are respectively:
- spatial: 8.79e-16, 4.11e-20, 5.13e-26;
- angular: 4.16e-20, 4.11e-20, 4.10e-20;
- temporal: 7.52e-24, 9.03e-21, 8.07e-20.

**Conclusion (NUMERIC):** the independently varied spatial, angular, and
temporal discretizations each show decreasing common-grid L1/L2 discrepancies
over the two tested refinement intervals, with mass conserved to machine
precision and negligible boundary occupancy. This is substantially stronger
than the earlier coupled-grid diagnostic and supports numerical stabilization
of this finite-time, regularized, finite-box computation. It is still not a
proof of convergence to a continuum kernel: only three levels per axis are
available, the common-grid comparison includes interpolation, and no
asymptotic regime or interpolation-error bound has been established. The
kernel is therefore suitable for the next controlled binocular comparison as
a **NUMERIC** object, not as an EXACT_CERTIFICATE or a mathematically
validated continuum Green function.
