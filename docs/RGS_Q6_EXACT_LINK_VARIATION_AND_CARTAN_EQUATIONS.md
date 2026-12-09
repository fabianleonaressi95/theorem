# Exact link variation: derivation and acceptance criteria for Q6 Cartan equations

**Status:** mathematical specification / next implementation milestone. This document does not claim that the exact link gradient or discrete Cartan theorem has been implemented.

## 1. Fixed conventions

For each canonically oriented Q6 edge e=(u,v), the independent variable is U_e in SL(2,C). The reverse transport is U_{vu}=U_e^{-1}. A face f=(v_0,v_1,v_2,v_3) has based holonomy

H_f=U_{v_0v_1} U_{v_1v_2} U_{v_2v_3} U_{v_3v_0}.

A vertex gauge transformation acts as U_{uv}->g_u U_{uv} g_v^{-1}; hence H_f->g_{v_0}H_fg_{v_0}^{-1}.

Use left-trivialized variations on a canonical edge:
U_e(t)=exp(t X) U_e, with X in sl(2,C). The six real Lorentz directions are a real basis of this Lie algebra.

## 2. Exact first variation of a plaquette

Write the oriented face product as H_f=P U_e Q when the face traverses e in its canonical direction. Then

delta H_f H_f^{-1}=Ad_P X.

If the face traverses the same edge in the reverse direction, write H_f=P U_e^{-1} Q. Then

delta H_f H_f^{-1}=-Ad_{P U_e^{-1}} X.

Thus, for every occurrence of e in f, define the signed insertion Y_{f,e}(X) by these expressions and sum if an edge occurs more than once (it does not in an elementary square). This is an exact group identity, not a finite-difference approximation.

For Omega_f=Log(H_f), on a fixed logarithm branch away from its cut and singular differential,

delta Omega_f = dexp_{Omega_f}^{-1}(Y_{f,e}(X)),

where dexp is the differential of the exponential map under the chosen left-trivialization. Equivalently, with the convention above,

dexp_Omega(Z)= integral_0^1 exp(s ad_Omega) Z ds
             = ((exp(ad_Omega)-I)/ad_Omega) Z,

and its inverse is applied only where this operator is invertible. Near identity it has the Bernoulli expansion

dexp_Omega^{-1}=I - (1/2)ad_Omega
                   + (1/12)ad_Omega^2
                   - (1/720)ad_Omega^4 + ... .

The implementation must document its branch, convergence radius / spectral conditions, and fallback behavior. A truncated matrix logarithm series is not a globally valid principal logarithm.

## 3. Propagation into curvature and the cell action

If F_f=A_f^{-1} Log(H_f), then

delta F_f=A_f^{-1} dexp_{Omega_f}^{-1}(Y_{f,e}(X)).

The Lorentz-vector representation used to transport coframes and the adjoint representation used for curvature must be differentiated consistently. For a cell transport P, a variation of any link on its spanning path contributes delta(Ad_P E); it cannot be omitted while varying a link-based action.

For the current one-point cell ansatz, the total derivative with respect to one link is therefore a sum of contributions from:
1. every face logarithm entering each incident 4-cell;
2. every coframe transport path in those cells;
3. every occurrence of the varied link in those paths;
4. the chosen quadrature and orientation factors.

The derivative is a covector on the link tangent space. It must be reported in a specified left- or right-trivialized basis; raw six numbers without this convention are not a gauge-covariant object.

## 4. Gauge covariance of the gradient

The action is a scalar under vertex gauge transformations. Its differential must therefore transform by the dual (coadjoint) action on each edge tangent/cotangent, with the source/target convention induced by the chosen trivialization. This law should be derived explicitly in code comments and tested by transforming:
- all links;
- all edge coframes;
- the perturbation generator X at the appropriate endpoint.

A test that only checks scalar action invariance does not establish covariance of its gradient.

## 5. Discrete equations: what must actually be shown

Let E_e denote the independent edge coframe and let U_e denote the independent Lorentz link. Define the two residual families by exact derivatives of the same action:

G_e = partial S_h / partial E_e,
K_e[X] = d/dt S_h(E, ..., exp(tX)U_e, ...) at t=0.

The finite-dimensional stationary equations are G_e=0 and K_e[X_A]=0 for every edge e and every basis generator X_A. The implementation must:
- compute these residuals at arbitrary admissible field configurations;
- compare analytic derivatives against central differences over a range of step sizes;
- test gauge covariance of the full residual arrays;
- test the discrete Noether identity associated with vertex gauge invariance;
- distinguish null modes from genuine equations.

Only after these tests may K_e be compared with a discrete transported-torsion equation. The face closure defect T_f is a useful diagnostic, but it is not automatically the Euler-Lagrange derivative with respect to U_e. The equality or weak-equivalence between the link equation and a suitable incidence-weighted torsion residual must be derived, including boundary terms and degeneracy assumptions.

Likewise, G_e=0 is the discrete coframe equation. Its equivalence to a discrete version of epsilon_{abcd} e^b wedge F^{cd}=0 requires a stated reconstruction map and test-space pairing. The continuum target is not itself a proof of the discrete identity.

## 6. Important geometric scope restriction

Q6 has 64 vertices, 192 edges and 240 square faces. Its 60 coordinate 4-subcubes are a combinatorial collection of four-dimensional cells. They are not a specified Lorentzian 4D cut-and-project geometry.

The current tensor-product Q1 gradients live on a selected coordinate 4-cube. The global 6D-to-4D map must be separately specified by:
- an explicit rank-four projection P_parallel and rank-two internal projection P_perp;
- a window W in the internal space;
- an acceptance-domain / boundary convention;
- an induced orientation, metric and cell-volume rule;
- a compatible refinement family.

Until those data exist, do not call the 4-cell sum a physical 6D-to-4D continuum limit.

## 7. Required test ladder

1. **Plaquette derivative:** analytic insertion formula versus central differences for every edge occurrence in representative faces, both orientations.
2. **Log derivative:** Frechet derivative of Log versus central differences; vary the branch distance and plaquette size.
3. **Transport derivative:** verify derivatives of Ad_P E when the perturbed link lies on each position of the transport path.
4. **Action derivative:** compare analytic and numerical coframe/link gradients on deterministic generic configurations and multiple step sizes.
5. **Gauge test:** transform fields and tangent generators, then verify the dual covariance law for the complete gradients.
6. **Noether test:** contract the edge gradients with infinitesimal vertex gauge variations and verify the discrete identity.
7. **Cartan test:** derive the finite-cell Euler-Lagrange equations and only then compare them with transported torsion and curvature residuals.
8. **Refinement test:** after defining a genuine projection/window family, measure convergence of fields, action and residuals.

## 8. Epistemic register

| Statement | Status |
|---|---|
| Plaquette holonomy transforms by based conjugation | Exact algebraic identity |
| First variation of H_f under a single link perturbation | Exact formula in §2 |
| Differential of Log on a fixed regular branch | Exact differential formula; implementation open |
| Full derivative of transported cell action | Open |
| Gauge covariance of complete gradients / discrete Noether identity | Open |
| Equivalence of link Euler-Lagrange equation and discrete Cartan torsion equation | Open |
| Equivalence of coframe Euler-Lagrange equation and discrete Einstein-Cartan equation | Open |
| Physical Lorentzian 6D-to-4D cut-and-project refinement limit | Open |

## 9. Relation to the existing audits

Reproduce the existing finite checks with:

```bash
python audits/rgs_q6_link_cartan_feec.py
python audits/rgs_discrete_cartan_action.py
```

Those scripts establish finite kinematic and prototype-action checks only. This specification deliberately narrows the next coding task to exact link differentiation, gauge-covariant gradient tests and the derivation of the discrete Euler-Lagrange equations.
