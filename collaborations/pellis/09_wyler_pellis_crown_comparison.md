# Wyler–Pellis comparison and a non-fitted crown correction test

Date: 2026-12-20

Status labels: **EXACT** for algebraic identities; **NUMERIC** for evaluated constants; **OPEN** for physical derivations.

## 1. Wyler's expression

Use the standard form
\[
\alpha_W=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,5!}\right)^{1/4},
\qquad
\alpha_W^{-1}=137.0360824481643374\ldots
\]
This is the Wyler constant, not an accepted first-principles prediction of QED.

For comparison, the CODATA value used in this audit is
\[
\alpha^{-1}_{\rm ref}=137.035999177.
\]
The relative difference of Wyler's inverse value from this reference is approximately +0.607659 ppm.

## 2. Relation to the Pellis core expression

The Pellis expression under audit is
\[
P_\varphi=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5}.
\]
The integer relation
\[
360=3\cdot 5!
\]
is exact. It is an arithmetic bridge between the visible integer factors in the two formulae; it does **not** by itself derive Wyler's factorial from the crown geometry, nor derive Pellis's 360.

The exponents have different roles:
- Wyler's fourth root acts on a dimensionless volume factor.
- Pellis uses powers \(\varphi^{-2},\varphi^{-3},\varphi^{-5}\), which are compatible with area-, volume-, and a proposed fifth-order scaling, respectively.
- Compatibility of exponents is not an operator derivation.

## 3. What a small modification would require

Consider only as a diagnostic the one-parameter deformation
\[
\alpha_W(g)=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4\,(5!)\,g}\right)^{1/4}.
\]
Then
\[
\alpha_W(g)^{-1}=\alpha_W(1)^{-1}g^{1/4}.
\]
To force agreement with the reference value one needs
\[
g=\left(\frac{137.035999177}{137.0360824481643374\ldots}\right)^4
=0.9999975693675140\ldots
\]
i.e. a relative adjustment of about -2.4306325 ppm in the denominator factor.

This is **not** a proposed physical correction: it is the exact amount of tuning required. Unless the same factor is independently derived from a normalized shell spectral invariant, inserting it would be curve-fitting.

## 4. Crown geometry: admissible dimensionless input

For a golden-ratio shell with radii \(R_{n+1}=R_n/\varphi\), the shell-to-ball volume fraction is
\[
\frac{V(R_n)-V(R_n/\varphi)}{V(R_n)}
=1-\varphi^{-3}.
\]
The corresponding surface-area fraction is
\[
1-\varphi^{-2}.
\]
These are exact dimensionless quantities. Neither is close to the required ppm correction, and neither may be inserted into Wyler's formula without a derivation of the relevant measure and exponent.

The normalized shell fractions are therefore useful geometric inputs for a future spectral calculation, not numerical correction factors.

## 5. Spectral route that could make the comparison meaningful

For a three-dimensional spherical shell \(a<r<b\), define the Laplacian with boundary conditions specified explicitly. For Dirichlet conditions, the radial determinant in angular sector \(\ell\) is
\[
j_\ell(ka)y_\ell(kb)-y_\ell(ka)j_\ell(kb)=0.
\]
For Neumann conditions, replace the spherical Bessel functions by their radial derivatives in the determinant. The spectrum then defines heat-trace coefficients and spectral zeta data.

A valid Wyler–crown bridge would have to:
1. specify the operator, boundary conditions, and normalization before looking at \(\alpha\);
2. identify a dimensionless spectral invariant;
3. derive its appearance and exponent from the geometry/group action;
4. calculate the result without a fitted scale or coefficient;
5. compare against CODATA only after the derivation is fixed.

## 6. Historical and methodological cautions

Robertson's 1971 comment questioned the radius choice in Wyler's bounded-space volume construction. Gilmore's 1972 response discussed the group-theoretic reason for the selected scaling. Adler's 1972 review characterized the physical status as open. Jentschura and Nándori (2014) review the historical attempts and their limitations.

The present audit does not settle those historical arguments. It records the reproducible numerical comparison and the exact tuning that would be needed for a small correction.

## 7. Verdict

- **EXACT:** \(360=3\cdot5!\); the shell fractions \(1-\varphi^{-2}\) and \(1-\varphi^{-3}\).
- **NUMERIC:** Wyler's inverse value and its +0.607659 ppm offset from the stated reference.
- **NUMERIC diagnostic only:** the denominator multiplier \(g\) needed to force agreement.
- **OPEN:** any derivation connecting Wyler's bounded-domain volume, Pellis's coefficients, and the spherical-crown spectral invariants.

No claim is made that modifying Wyler's formula in this way derives the fine-structure constant.

## References

1. A. Wyler, *L'espace symétrique du groupe des équations de Maxwell*, C. R. Acad. Sci. Paris 269, A743–A745 (1969); and *Les groupes des potentiels de Coulomb et de Yukawa*, C. R. Acad. Sci. Paris 271, 186–188 (1971).
2. B. Robertson, *Wyler's Expression for the Fine-Structure Constant*, Phys. Rev. Lett. 27, 1545 (1971), DOI: 10.1103/PhysRevLett.27.1545.
3. R. Gilmore, *Scaling of Wyler's Expression for α*, Phys. Rev. Lett. 28, 462 (1972), DOI: 10.1103/PhysRevLett.28.462.
4. S. L. Adler, *Theories of the Fine Structure Constant α*, Fermilab report 72/059-T (1972).
5. U. D. Jentschura and I. Nándori, *Attempts at a determination of the fine-structure constant from first principles: a brief historical overview*, Eur. Phys. J. H 39, 591–613 (2014), arXiv:1411.4673.
6. Wolfram MathWorld, *Wyler's Constant*, https://mathworld.wolfram.com/WylersConstant.html.
