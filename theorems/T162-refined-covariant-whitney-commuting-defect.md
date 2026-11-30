# T162 — Refined-mesh scaling of the covariant Whitney commuting defect

**Date:** 30 November 2026  
**Classification:** finite numerical refinement study of the T160 local covariant Whitney commutator, using the fixed parent normal map of T158/T159.  
**Status:** the measured surface-RMS defect decreases approximately as (m^{-1}) over refinement factors (m=1,2,3,4). This is evidence for first-order decay on the tested meshes, not an analytic estimate or a curved-FEEC convergence theorem.

**CI:** [GitHub Actions run 46411784669 — all steps successful](https://github.com/fabianleonaressi95/theorem/actions/runs/46411784669). Machine-readable artifact: [t162-refined-covariant-whitney-commuting-defect](https://github.com/fabianleonaressi95/theorem/actions/runs/46411784669/artifacts/15374531580).

## 1. Fixed geometry and connection

T159 refines the 32–90–60 centroid-fan mesh by conforming barycentric subdivisions. T162 evaluates the T160 commutator on exactly those four meshes:
[
(32,90,60), (122,360,240), (272,810,540), (482,1440,960).
]
The normal map is held fixed at the parent level. For a fine triangle (T_h) contained in parent triangle (T), its parent barycentric map (B_T) is used at every fine quadrature point:
[
lambda_{m parent}=lambda_{m fine}B_T,qquad
n_x=
rac{lambda_{m parent}cdot(n_{v_0},n_{v_1},n_{v_2})}
{|lambda_{m parent}cdot(n_{v_0},n_{v_1},n_{v_2})|}.
]
No normal field is re-fitted on the refined mesh. The fine nodal frames use T159's vesica-axis atlas with its coordinate-chart fallback. Edge links are the minimal (SO(3)) rotations between fine nodal normals, projected to these local (SO(2)) frames.

## 2. Defect evaluated

For each fine triangle, the path transports (Q_{v,T_h}(x)) follow the T158 route from a vertex to the interior point and then to the local base vertex. The coefficient-wise commutator is
[
mathfrak C_{h,T_h}u=
d!left(sum_vlambda_vQ_{v,T_h}(x)u_vight)
-sum_{(a,b)}Q_{b,T_h}(x)(u_b-U_{ab}u_a)
(lambda_a,dlambda_b-lambda_b,dlambda_a).
]
The derivatives of the path-transport factors are included by centred finite differences in the two independent barycentric coordinates. The two steps are (10^{-4}) and (5\times10^{-5}); a Duffy-transformed tensor Gauss–Legendre rule of order 3 is used.

The reported surface RMS is the square root of the integrated coefficient-matrix Frobenius norm squared, divided by total surface area. This is a fixed, explicit diagnostic norm; it is not asserted to be the optimal FEEC operator norm.

## 3. Numerical results

| Refinement (m) | Cells (V-E+F) | Surface RMS, (h=10^{-4}) | Surface RMS, (h=5\times10^{-5}) | (m\times) finest RMS |
|---:|---:|---:|---:|---:|
| 1 | 32–90–60 | 0.375602026780 | 0.375602027023 | 0.375602027 |
| 2 | 122–360–240 | 0.192179907981 | 0.192179908011 | 0.384359816 |
| 3 | 272–810–540 | 0.128823249395 | 0.128823249404 | 0.386469748 |
| 4 | 482–1,440–960 | 0.096858272204 | 0.096858272208 | 0.387433089 |

The relative changes between the two derivative steps are:
[
6.47\times10^{-10},quad
1.57\times10^{-10},quad
6.87\times10^{-11},quad
3.79\times10^{-11}.
]
Thus the finite-difference derivative is stable at each refinement level to the displayed precision.

The successive observed decay orders, computed as
[
p_m=\frac{\log(C_m/C_{m+1})}{\log((m+1)/m)},
]
are
[
p_1=0.96675,qquad p_2=0.98650,qquad p_3=0.99135.
]
The near-constant values of (m C_m) and observed orders close to one are consistent with
[
\boxed{\|mathfrak C_h\|_{\rm RMS}=O(h)}
]
for this family of refinements and this diagnostic norm.

## 4. What this does and does not establish

**Numerically supported**
- The covariant Whitney commutator decreases on all three refinement transitions.
- The observed order approaches one over the tested levels.
- The derivative estimate is stable under halving the finite-difference step.
- The same parent normal map and pullback connection are used at every level.

**Not proved**
1. No uniform bound (\|mathfrak C_hu\|\le Ch\|u\|_X) has been derived.
2. The four-level slope does not establish asymptotic order for arbitrarily fine meshes.
3. No commuting projection, discrete stability estimate, Mosco convergence, or compactness theorem has been proved.
4. The result is only for the supergolden parent geometry; a regular-control refinement comparison is not included in T162.
5. Convergence of the full Hodge spectra/eigenspaces and a Q6/RGS chain map remain open.

The first-order defect is a useful mathematical constraint: any future curved-FEEC theorem must accommodate this measured (O(h))-type commutator, or replace the interpolant by a corrected one with a better consistency order. It must not simply import the flat FEEC commuting-projection theorem, because (D_1^AD_0^A\ne0).

## 5. Conclusion

T160 showed that the T158 interpolation does not commute exactly with the covariant derivative on the coarse mesh. T162 shows that this defect decreases approximately linearly under the tested conforming refinements when the parent normal map is held fixed. This is the first quantitative refinement evidence for the consistency defect itself. It is not yet a proof of spectral convergence or a continuum curved-FEEC error theorem.

## 6. Reproduction

```bash
python scripts/audit_t162_refined_covariant_whitney_commuting_defect.py
python -m unittest tests.test_t162_refined_covariant_whitney_commuting_defect
```

Machine-readable report: `results/json/t162_refined_covariant_whitney_commuting_defect.json`. Workflow: `.github/workflows/t162-refined-covariant-whitney-commuting-defect.yml`.
