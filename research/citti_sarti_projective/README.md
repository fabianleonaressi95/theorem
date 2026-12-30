# Citti–Sarti: fixed-field projective coupling audit

## Scope

This audit tests one precise modification of the Citti–Sarti variational model: replacing the oriented coupling \`|∇u-A|²\` by the regularized projective coupling

\`Φδ(∇u,[A]) = |∇u|² + |A|² - 2|A|(sqrt((n·∇u)²+δ²)-δ)\`,

where \`n=A/|A|\` on the active set. The expression is unchanged by \`A -> -A\`; the original oriented coupling is not.

The computation is a **reduced fixed-field subproblem**: \`A\` is obtained from the gradient of a Gaussian-smoothed synthetic stimulus and then held fixed while \`u\` is minimized. The directional regularizer \`|X_{1,A}A|²\` is computed and included as a constant in the reported energy; because \`A\` is frozen, it does not affect the minimizer. This is not the full joint minimization in \`(u,A)\` and does not compare the horizontal and diagonal Citti–Sarti models.

## Stimuli

Four parametric pacman inducers generate square and diamond Kanizsa-like stimuli at 0°, 6°, and 12° common opening-direction offset. These are synthetic proxies, not the original 128×128 natural-image samples or the exact stimuli used in Citti & Sarti (2022). The completion score is an operational image statistic, not a validated psychophysical measure.

## Numerical method

- Forward-difference gradient with zero terminal differences.
- Its exact discrete adjoint is used in the optimizer gradient.
- \`A\` is the forward gradient of a Gaussian-smoothed stimulus.
- \`u\` is minimized with SciPy L-BFGS-B.
- Both \`A\` and \`-A\` are tested for each model and each stimulus.
- Algebraic regressions check the discrete adjoint, projective sign invariance, the oriented sign identity, and the derivative of \`Φδ\` by finite differences.

Run:

\`\`\`bash
python scripts/audits/citti_sarti_projective_kanizsa_audit.py \\
  --size 64 --maxiter 300 --out /tmp/citti_sarti_projective_audit
\`\`\`

Dependencies: Python 3, NumPy, SciPy.

## Results of the recorded run

Grid 64×64, Gaussian sigma 1.5, regularization parameter δ=0.001, L-BFGS-B maximum 300 iterations. All 24 optimizations converged.

- Projective solutions for \`A\` and \`-A\` had relative solution gap 0 in all six stimulus cases.
- Oriented solutions had relative solution gaps between 0.196466 and 0.205945.
- The discrete adjoint residual was \`7.11e-15\`.
- The projective coupling sign-invariance residual was exactly 0 in the regression sample.
- The projective coupling gradient finite-difference relative residual was approximately \`5.39e-10\`.

These are NUMERIC results for this synthetic fixed-field problem. They do not show that the projective model is perceptually superior, reproduce the published Kanizsa results, or validate the complete Citti–Sarti model.

## Epistemic status

- **PROVED (algebraic):** \`Φδ(g,[A]) = Φδ(g,[-A])\` for every \`g\`, \`A\`, and \`δ>0\`; the oriented coupling changes under sign reversal in general.
- **NUMERIC:** the finite-grid optimizer reproduces this distinction on the six synthetic stimuli.
- **OPEN:** joint minimization in \`(u,A)\`, a mathematically complete projective Euler–Lagrange system, singularity handling at \`A=0\`, comparison with the original paper's actual image data, and psychophysical validation.

## Primary reference

G. Citti and A. Sarti, “Neurogeometry of Perception: Isotropic and Anisotropic Aspects,” *Axiomathes* 32 (2022), 817–840, DOI: 10.1007/s10516-019-09426-1; preprint arXiv:1906.03495.
