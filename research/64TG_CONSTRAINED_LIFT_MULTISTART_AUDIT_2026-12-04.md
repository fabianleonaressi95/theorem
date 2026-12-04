# 64-TG constrained-lift: independent multi-start audit

**Purpose.** Revisit the first infeasible returned iterate of the merged nonlinear constrained-lift experiment (PR #802) at Gray-path sample 20, without treating SLSQP termination as a geometric theorem.

The existing experiment uses 12 prescribed cuboctahedral anchors, 51 interior variables, the FCC graph Dirichlet objective, and 168 signed-volume inequalities. The previous run reported feasible returned iterates through frame 19 and a first infeasible returned iterate at frame 20. This new audit reaches frame 20 from the last feasible continuation point and tests six deterministic initializations:

1. last feasible continuation point;
2. unconstrained graph-harmonic minimizer;
3. their midpoint;
4. three reproducible perturbations of the last feasible point.

For every start it records the initial and final minimum constraint margin, SLSQP status/message, iteration count, objective, and minimum oriented-volume ratio. A feasible returned point at frame 20 would show that the previous failure was initialization/optimizer dependent at that sample. If no start is feasible, the conclusion is only that this finite search did not find one.

**Explicit limits:** this is not a global feasibility certificate, not a proof of nonexistence, not a full-path immersion, and not a test of global injectivity or collision freedom. The prescribed 12-anchor Gray path is a numerical sample. A subsequent continuation study would still be needed even if frame 20 is feasible.

Reproduce with:

```bash
python -m unittest tests.test_64tg_constrained_lift_multistart -v
python audits/audit_64tg_constrained_lift_multistart.py --ds 0.06 --eps 1e-5 --target-frame 20
```
