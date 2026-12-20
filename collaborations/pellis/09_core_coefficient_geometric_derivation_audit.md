# Pellis GSR — independent derivation audit of the core coefficients

**Date:** 2026-12-20  
**Status:** coefficient-origin audit; exact identities separated from geometric derivations.  
**Parent:** PR #1640, collaborations/pellis/08_gsr_source_equation_corrections.md  
**Question:** do the concentric golden-sphere geometry and its standard scalar mode problems derive the three coefficients in
\[
P_{\rm core}(\varphi)=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5}?
\]

## 1. Result in brief

**Not from the geometry specified so far.** The hierarchy
\[
r_n=R_0\varphi^{-n},\qquad n\geq0,
\]
does derive the exponents \(2\) and \(3\) for surface-area and volume scaling. It does **not** by itself derive the numerical multipliers \(360\), \(-2\), or the factor \(3^{-5}\) in the final correction.

The terms have different mathematical characters:

- \(360\varphi^{-2}\): exponent \(2\) is compatible with surface-area scaling. The multiplier \(360\) is not the Euclidean area coefficient of a sphere; it could be an angular convention (degrees per full turn), but that is not yet a physical derivation of a surface contribution.
- \(-2\varphi^{-3}\): exponent \(3\) is compatible with volume scaling. The negative sign is incompatible with a positive volume or positive modal-probability contribution. The magnitude \(2\) could be associated with \(\chi(S^2)=2\), but using it as a signed topological term would be a new model postulate.
- \((3\varphi)^{-5}\): the fifth power is not fixed by the three-dimensional volume law (exponent \(3\)) or surface law (exponent \(2\)). A fifth-order mode, coupling, or invariant could in principle produce it, but no such operator or boundary calculation has been supplied. The factor \(3\) also needs an independent origin.

Thus the core expression is an **EXACT algebraic expression** once stated, but its coefficient interpretation is **OPEN**. Numerical agreement with \(\alpha^{-1}\) does not close that gap.

## 2. What the concentric geometry actually derives

For the inward hierarchy, the radius, surface area, ball volume, and shell volume are
\[
r_n=R_0\varphi^{-n},
\]
\[
A_n=4\pi r_n^2=4\pi R_0^2\varphi^{-2n},
\]
\[
B_n=\frac{4\pi}{3}r_n^3
=\frac{4\pi}{3}R_0^3\varphi^{-3n},
\]
\[
V_n=B_n-B_{n+1}
=\frac{4\pi}{3}R_0^3\varphi^{-3n}(1-\varphi^{-3}).
\]

These formulae give exact scale exponents. The Euclidean prefactors \(4\pi\) and \(4\pi/3\) are fixed by area and volume measure; they are not \(360\) and \(-2\).

The convergent sums are
\[
\sum_{n=0}^{\infty}\varphi^{-2n}
=\frac{1}{1-\varphi^{-2}}=\varphi,
\qquad
\sum_{n=0}^{\infty}\varphi^{-3n}
=\frac{1}{1-\varphi^{-3}}=\frac{\varphi^2}{2}.
\]
Thus unweighted surface and ball-volume scale sums give \(\varphi\) and \(\varphi^2/2\), not the coefficients in \(P_{\rm core}\). Physical areas and volumes retain their dimensional prefactors and units; a dimensionless constant requires a declared normalization.

### 2.1 Shell geometry

For the shell between \(r_{n+1}\) and \(r_n\),
\[
V_n=\frac{4\pi}{3}R_0^3\varphi^{-3n}(1-\varphi^{-3}),
\qquad
d_n=r_n-r_{n+1}=R_0\varphi^{-(n+2)}.
\]
The scalar radial Dirichlet wave numbers for \(\ell=0\) are
\[
k_{n,q}=\frac{q\pi}{d_n}
=\frac{q\pi\varphi^{n+2}}{R_0}.
\]
This determines the scale dependence of those modes. It does not yield a dimensionless fifth-order correction \((3\varphi)^{-5}\) without an additional specified observable and normalization.

## 3. Term-by-term origin test

| Core term | What geometry supports | What remains un-derived | Status |
|---|---|---|---|
| \(360\varphi^{-2}\) | Surface scale exponent \(2\) | Why the surface contribution is multiplied by \(360\), and which dimensionless normalization converts area into this term | Exponent: EXACT; coefficient: OPEN |
| \(-2\varphi^{-3}\) | Volume scale exponent \(3\) | Why a positive volume contribution enters with a minus sign; whether \(2\) is a topological index, boundary subtraction, or another independently defined quantity | Exponent: EXACT; signed coefficient: OPEN |
| \((3\varphi)^{-5}\) | No direct area/volume scaling law gives exponent \(5\) | The operator, mode, invariant, or perturbation expansion that fixes both \(3\) and order \(5\) | OPEN |

### 3.1 The number 360

A full planar turn is \(2\pi\) radians or \(360^\circ\). Therefore \(360\) can be introduced by expressing a full turn in degrees. But a physical scalar observable cannot depend on whether angles are measured in degrees or radians. If the coefficient is genuinely angular, the formula must state the compensating unit conversion and the dimensionless angular observable.

For a round sphere, Euclidean area is \(4\pi R^2\), not \(360R^2\). A normalization such as area divided by a reference area could remove units, but the reference area and the reason for the factor \(360/(4\pi)\) must be independently specified. Choosing that normalization to recover the desired coefficient would be calibration, not derivation.

**Conclusion:** \(360\) is recognizable as a conventional angular count, but it is not forced by the concentric-sphere area measure.

### 3.2 The number -2

The volume of a ball and the volume of a shell are positive. A sum of such volumes with nonnegative weights is nonnegative. Likewise, spectral probabilities \(p_j=|c_j|^2\) are nonnegative. Hence \(-2\varphi^{-3}\) cannot be a positive volume or probability contribution.

There is a mathematically meaningful nearby invariant:
\[
\chi(S^2)=2.
\]
A term \(-\chi(S^2)\varphi^{-3}\) would have the displayed coefficient and sign. However, the Euler characteristic is a topological invariant of the sphere; it is not the volume coefficient. To use it, one must define an action or observable in which the Euler characteristic enters with a minus sign and is multiplied by \(\varphi^{-3}\). No such functional follows from the radius hierarchy alone.

This is a **candidate interpretation to test**, not a derivation and not a claim about Pellis's stated intent.

### 3.3 The fifth-order correction and the factor 3

The geometry supplies powers \(R^2\) for area and \(R^3\) for volume. The radial shell eigenvalue scales as \(d^{-2}\), while the wave number scales as \(d^{-1}\). None of these standard scalings alone selects a fifth inverse power.

A factor \(3\) might refer to spatial dimension, a mode multiplicity, a normalization, or a separate geometric length ratio. These possibilities are not interchangeable. The fact that the model is three-dimensional does not prove that every correction should be divided by \(3^5\).

To derive this term one needs:
1. a specified field and self-adjoint operator;
2. a mode or invariant whose perturbative order is exactly five;
3. a derivation of the factor \(3\) from the operator, geometry, or symmetry;
4. a normalization fixed without reference to \(\alpha^{-1}\);
5. an error-controlled calculation showing omitted orders are smaller.

Until then the fifth-order term is a proposed algebraic correction, not a consequence of the concentric spheres.

## 4. No-go statement for a purely positive geometric sum

Suppose a construction uses only positive surface and volume measures of the nested spheres, with nonnegative coefficients:
\[
Q=\sum_n a_n A_n+\sum_n b_n B_n,\qquad a_n,b_n\geq0,
\]
where the sums converge. Then \(Q\geq0\). After any positive normalization, every individual geometric contribution remains nonnegative.

Therefore this class of constructions cannot generate a negative volume term \(-2\varphi^{-3}\). A signed term requires additional structure: an oriented boundary contribution, a topological action, a subtraction of reference configurations, or an interaction energy that is not itself a positive measure. That structure must be defined and justified before evaluating the target number.

This no-go result is exact for the stated positive-sum class. It does not rule out signed actions or other models.

## 5. Requirements for a genuine coefficient derivation

A derivation should fix every coefficient before the final comparison:

1. **Geometry:** specify surface, ball, or shell, and fix the index convention.
2. **Field:** choose scalar Helmholtz, Maxwell, or another field equation; specify medium and boundary conditions.
3. **Spectrum:** derive eigenvalues and degeneracies, including zero and boundary modes.
4. **Observable:** define the dimensionless quantity (area, volume, action, spectral trace, determinant, or expectation).
5. **Normalization:** fix reference scales and angular units independently of \(\alpha\).
6. **Signs:** derive any negative contribution from an oriented boundary, topological term, interaction, or subtraction principle.
7. **Fifth order:** show which expansion produces order five and why its coefficient contains \(3^{-5}\).
8. **Prediction:** freeze all choices and compare with \(\alpha^{-1}\), including uncertainty and sensitivity.

A spectral route could start from a specified self-adjoint operator \(L\) and define a heat trace
\[
K(t)=\operatorname{Tr}(e^{-tL})
\]
or a regularized determinant. Its coefficients are determined by the operator, geometry, and boundary conditions. They cannot be selected afterward to match the three terms. No heat-kernel coefficients are asserted here.

## 6. Exact algebra versus physical claim

The core expression has the exact value
\[
P_{\rm core}(\varphi)
=\frac{264373-88447\sqrt5}{486}
=137.0359991647656393\ldots.
\]
This is an exact evaluation of the expression, not a derivation of why nature should select its coefficients.

| Statement | Classification |
|---|---|
| \(A_n\propto\varphi^{-2n}\) | EXACT geometry |
| \(B_n\propto\varphi^{-3n}\) | EXACT geometry |
| \(\sum\varphi^{-2n}=\varphi\) | EXACT identity |
| \(\sum\varphi^{-3n}=\varphi^2/2\) | EXACT identity |
| \(360\) follows from sphere area | NOT ESTABLISHED |
| \(-2\) follows from positive ball/shell volume | FALSE |
| \(-2\) could be \(-\chi(S^2)\) in a new signed functional | CONDITIONAL / OPEN |
| \((3\varphi)^{-5}\) follows from the radial \(\ell=0\) shell spectrum | NOT ESTABLISHED |
| The core expression has the displayed quadratic-algebraic value | EXACT |
| The geometry derives \(\alpha^{-1}\) | OPEN |

## 7. Recommended next experiment

Do **not** alter the three coefficients yet. For one explicitly declared shell problem, compute the scalar spectrum and its first spectral invariants under Dirichlet and Neumann boundary conditions. Compare mode counts, heat-trace coefficients, and boundary terms with the proposed exponents \(2,3,5\).

If a coefficient \(360\), \(-2\), or \(3^{-5}\) appears, record the theorem and hypotheses that force it. If it does not, preserve the distinction between Pellis's numerical ansatz and the independently derived shell spectrum. This tests the geometric interpretation without reverse-engineering the target.

## References already present in the Pellis dossier

- Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, SSRN 5473588, DOI 10.2139/ssrn.5473588; source locators in collaborations/pellis/14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md, §2.
- Independent formula and spectral audit in collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md, §§C.1–C.11.
- Corrected radius convention, shell spectrum, and operator limitations in collaborations/pellis/08_gsr_source_equation_corrections.md.
