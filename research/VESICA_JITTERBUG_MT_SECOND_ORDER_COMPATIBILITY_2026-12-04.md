# Second-order compatibility on Stachel's tetrahedral HEUREKA branch M_T

**Date:** 4 December 2026  
**Scope:** independent follow-up to the Case-3/M_O second-order obstruction.  
**Model:** ideal 20-body / 24-revolute-joint HEUREKA assembly, reconstructed from Stachel's tetrahedral branch coordinates.  
**Status:** NUMERICALLY VERIFIED second-order compatibility at five interior M_T samples; not a global finite-motion theorem and not a 64-TG immersion.

## 1. Why this is a separate test

The merged M_O/Case-3 audit found a nonzero left-null Hessian projection at one singular static lift. That result cannot be transferred to M_T. Stachel's M_T is a distinct tetrahedral one-parameter family: four tetrahedron faces each carry two complementary equilateral panels, yielding eight panels and twelve shared DAP points.

The existing M_T reconstruction and Jacobian audits establish the geometric family and rank-113 instantaneous mobility at five samples. This follow-up tests the missing second-order condition on that same branch.

## 2. Nonlinear closure model

For each of 24 panel-DAP revolute connections, the closure map imposes three point-coincidence residuals and two independent axis-collinearity residuals:
\[
F:SE(3)^{20}\to\mathbb R^{120}.
\]
The DAP axes intersect at their shared joint centre and have oriented dot product (1/3), consistent with the alternating panel-normal convention in the M_T reconstruction.

The branch tangent is not guessed from a null vector: it is independently obtained by differentiating the reconstructed body poses with respect to Stachel's \\(\\lambda\\) parameter. It is then checked against the numerical Jacobian kernel.

For a tangent (v\in\ker J), second-order compatibility requires
\[
Ja+H[v,v]=0,\qquad Y^TH[v,v]=0,\quad Y\text{ spans }\ker J^T.
\]
A nonzero projection obstructs the tangent. A zero projection passes only this necessary local test.

## 3. Numerical protocol

- Interior samples: \\(\\lambda\\in\\{0.1,0.2,1/3,0.4,0.49\\}\\).
- Jacobian: central finite differences in world-twist coordinates, step (2\\times10^{-6}).
- Rank threshold: \\(\\max(10^{-9},10^{-9}s_{\\max})\\).
- Branch tangent: central difference of exact M_T poses with \\(\\Delta\\lambda=2\\times10^{-6}\\).
- Hessian: central directional second difference at \\(h=2\\times10^{-3},10^{-3},5\\times10^{-4}\\).
- Left-null projection computed from the SVD left singular vectors after rank 113.

## 4. Results

All five samples have 20 bodies, 24 revolute joints, 120 scalar constraints, Jacobian rank 113, right nullity 7, and left nullity 7. Six right-null directions are rigid (SE(3)) motions; the remaining direction aligns with the independently differentiated M_T branch tangent.

| \\(\\lambda\\) | \\(\\|F(q_0)\\|\\) | \\(\\|Jv\\|\\) | \\(\\sigma_{\\min}^{+}(J)\\) | max \\(\\|Y^TH[v,v]\\|\\) |
|---:|---:|---:|---:|---:|
| 0.1 | \\(6.31\\times10^{-16}\\) | \\(5.00\\times10^{-11}\\) | 0.18412 | \\(7.18\\times10^{-10}\\) |
| 0.2 | \\(1.09\\times10^{-15}\\) | \\(4.55\\times10^{-11}\\) | 0.16136 | \\(1.17\\times10^{-9}\\) |
| 1/3 | \\(7.61\\times10^{-16}\\) | \\(4.15\\times10^{-11}\\) | 0.10929 | \\(1.05\\times10^{-9}\\) |
| 0.4 | \\(3.58\\times10^{-16}\\) | \\(3.70\\times10^{-11}\\) | 0.07072 | \\(1.06\\times10^{-9}\\) |
| 0.49 | \\(6.35\\times10^{-16}\\) | \\(3.58\\times10^{-11}\\) | 0.00742 | \\(9.51\\times10^{-10}\\) |

Across the three Hessian step sizes, the projected norms remain at numerical-noise scale (below (1.2\\times10^{-9})); there is no stable nonzero obstruction analogous to the M_O Case-3 value (0.0711). The raw \\(\\|H[v,v]\\|\\) is nonzero, as expected: its component in the Jacobian range can be balanced by the second-order acceleration (a). The left-null component is the decisive test.

## 5. Interpretation and limits

**Result:** the exact M_T branch tangent passes the second-order left-null compatibility condition at all five tested interior samples. This is consistent with the explicitly reconstructed one-parameter coordinate family and sharply distinguishes M_T from the singular M_O Case-3 lift.

This does not prove a new branch or a two-dimensional configuration surface: M_T is already a one-parameter family. It does not show that M_O and M_T meet; their panel-plane multiplicity invariant excludes that identification as full eight-panel configurations. It also does not establish a 64-TG-to-Jitterbug configuration-space map, a cellular immersion, collision-free physical construction, or a nonzero mechanical curvature two-form.

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| M_T exact panel/joint coordinate family | ANALYTICALLY RECONSTRUCTED; NUMERICALLY VERIFIED in prior audit |
| Rank 113 / one internal instantaneous DOF at five samples | NUMERICALLY VERIFIED in prior audit and independently rechecked here |
| M_T branch tangent lies in \\(\\ker J\\) | NUMERICALLY VERIFIED here |
| \\(Y^TH[v,v]\\) vanishes to numerical precision at five samples | NUMERICALLY VERIFIED here |
| M_T local second-order compatibility | NUMERICALLY VERIFIED at five interior samples |
| finite global mechanism beyond the explicit coordinate family | Not claimed |
| M_O and M_T are one connected configuration family | EXCLUDED by panel-plane multiplicity invariant |
| full 64-TG geometric immersion into Jitterbug | OPEN |
| nonzero mechanical curvature from M_T alone | NOT ESTABLISHED |

## References

- H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (1991; publ. 1994), 447-459, especially pp. 455-458, Figs. 7-8.
- research/VESICA_JITTERBUG_HEUREKA_TETRAHEDRAL_BRANCH_MT_AUDIT_2026-12-03.md
- research/VESICA_JITTERBUG_CASE3_SECOND_ORDER_OBSTRUCTION_2026-12-03.md
