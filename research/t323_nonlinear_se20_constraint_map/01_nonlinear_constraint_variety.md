# T323 — Nonlinear revolute-constraint variety on `SE(3)^20`

## Purpose

T321 gives an explicit finite-pose curve on Stachel's (M_O) branch. T323
takes the next logically necessary step: freeze the body-local hinge data and
write the actual finite-pose constraint map
[
F:SE(3)^{20}\longrightarrow\mathbb R^{120}.
]
This removes any ambiguity between a path of abstract axis directions and a
motion of the complete rigid-body assembly.

## Fixed body-local data

At the reference configuration (t_0=1/2), each of the 24 panel–DAP
incidences supplies:
- a point (cin\mathbb R^3) in the panel frame;
- a point (din\mathbb R^3) in the DAP frame;
- unit axis directions (a,b) in the respective body frames.

For body poses (X_P=(R_P,p_P)) and (X_D=(R_D,p_D)), the five scalar
constraints for that hinge are
[
R_Pc+p_P-(R_Dd+p_D)=0,
]
and
[
\big((R_Pa)\times(R_Db)\big)\cdot R_Pe_1=0,
\qquad
\big((R_Pa)\times(R_Db)\big)\cdot R_Pe_2=0.
]
Here (e_1,e_2) are the first two coordinate vectors of the panel frame.
The latter two equations express parallelism of the two revolute axes; the
cross product is perpendicular to (R_Pa), so these are the two independent
angular constraints near the reference configuration.

Stacking all 24 hinges gives 120 equations in 20 rigid-body poses. Six
dimensions are the global (SE(3)) gauge freedom.

## T323 regression

The audit:
1. freezes all local hinge points and axes at (t_0=1/2);
2. evaluates the same (F) on seven T321 poses, (t=1/8,2/8,\ldots,7/8);
3. checks that the local hinge data reconstructed from T321 remain constant;
4. computes a central finite-difference Jacobian in 120 pose coordinates.

Expected regression: all seven configurations satisfy (F=0) to numerical
precision and the Jacobian has rank 113 (nullity 7) at each sample.

Run:
```sh
python scripts/audits/t323_nonlinear_se20_constraint_map.py
```

## Interpretation and boundary

- **ANALYTIC MODEL:** the fixed-local-data equations are the standard finite
  revolute-joint constraints for the 20-body assembly.
- **NUMERIC:** the sampled residuals, local-data invariance and
  finite-difference Jacobian ranks are executable regressions.
- **OPEN:** determine the connected components and singular strata of
  (F^{-1}(0)), and decide whether a continuous full-pose path connects the
  (M_O) and (M_T) families. T323 does not claim that connection.
