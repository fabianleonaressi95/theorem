# Nine-loop Jitterbug refinement and sensitivity audit

This companion audit separates three distinct questions:

1. **Quadrature refinement:** compare the complete \(9\times9\) inductance matrix at one identical initial physical configuration for nested source-circle segment counts \(64,128,256\) and triangular-edge subdivisions \(3,6,12\). Relative Frobenius differences are measured against the finest computed matrix. The finest value is a numerical reference, not an exact solution.
2. **Core-radius sensitivity:** compare \(a_c=2a_0,a_0,a_0/2\) at fixed polygonal resolution. This is a change in the regularized kernel/model, not a discretization refinement. It must not be reported as a convergence error.
3. **Gray-path step sensitivity:** compare frame count, path arclength and duration at the declared constant speed for \(ds=0.24,0.12,0.06\). This checks the geometric clock's sampled path length only; it does not claim matched-time convergence of the full \(L(t)\) trajectory.
1. **Quadrature refinement:** compare the complete \(9\times9\) inductance matrix at one identical initial physical configuration for nested source-circle segment counts \(128,256,512\) and triangular-edge subdivisions \(6,12,24\). Relative Frobenius differences are measured against the finest computed matrix. The finest value is a numerical reference, not an exact solution.
2. **Core-radius sensitivity:** compare \(a_c=2a_0,a_0,a_0/2\) at fixed polygonal resolution. This is a change in the regularized kernel/model, not a discretization refinement. It must not be reported as a convergence error.
3. **Gray-path step sensitivity:** compare frame count, path arclength and duration at the declared constant speed for \(ds=0.06,0.03,0.015\). This checks the geometric clock's sampled path length only; it does not claim matched-time convergence of the full \(L(t)\) trajectory.

The report records the minimum eigenvalue for each quadrature and core-radius setting. Symmetric assembly guarantees reciprocity algebraically, but does not by itself prove positive semidefiniteness. Any materially negative eigenvalue is a warning requiring investigation, not something to clip away.

Reproduce with:

\`\`\`bash
python -m unittest tests.test_jitterbug_nine_loop_refinement -v
python audits/jitterbug_nine_loop_refinement.py --core-radius-m 0.005 --output jitterbug-nine-loop-refinement.json
\`\`\`

**Epistemic status:** numerical sensitivity audit. No asymptotic convergence theorem, calibrated winding model, physical actuator solution or experimental validation is claimed.


The companion workflow is deliberately isolated from the primary nine-loop circuit workflow so failures and numerical claims remain separately attributable.
