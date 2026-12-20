# D5-IV radial operator and the Pellis shell comparison

**Date:** 20 December 2026  
**Status:** exact symmetric-space reduction under a declared normalization; comparison with Pellis remains conditional.  
**Parent:** PR #1648, \`09_wyler_d5_cartan_q6_spectral_crosswalk.md\`.

## 1. The symmetric space behind the Lie ball

The type-IV domain of complex dimension five is the bounded realization of the Hermitian symmetric space
\[
X=SO_0(2,5)/(SO(2)\times SO(5)).
\]
Its real dimension is \(10\) and its real rank is \(2\). Thus its invariant radial coordinates are a pair \(t=(t_1,t_2)\) in a positive Weyl chamber, not a single Euclidean radius.

For \(SO_0(2,5)\), choose restricted roots
\[
\Sigma^+=\{e_1-e_2,\ e_1+e_2,\ e_1,\ e_2\}.
\]
The restricted root system is \(B_2\). With the standard \(SO_0(p,q)\) multiplicity convention for \(p=2,q=5\),
\[
m_{e_1-e_2}=m_{e_1+e_2}=1,\qquad
m_{e_1}=m_{e_2}=q-p=3.
\]
The half-sum of positive restricted roots, counted with multiplicity, is
\[
\rho=\frac12\sum_{\alpha\in\Sigma^+}m_\alpha\alpha
=\frac12\big[(e_1-e_2)+(e_1+e_2)+3e_1+3e_2\big]
= \frac52 e_1+\frac32 e_2.
\]

The rank-two structure is consistent with the Cartan-domain rank, but it is a different datum from the complex dimension five and from the degree-five Hua polynomial.

## 2. Radial Jacobian

In geodesic polar coordinates associated with the chosen positive chamber, the radial density is, up to a positive constant,
\[
J(t_1,t_2)=
\sinh(t_1-t_2)\sinh(t_1+t_2)
(\sinh t_1)^3(\sinh t_2)^3,
\]
on the chamber \(t_1>t_2>0\).

This follows from the general symmetric-space polar density
\[
J(t)=\prod_{\alpha\in\Sigma^+}
(\sinh\alpha(t))^{m_\alpha}.
\]
Changing the normalization of the invariant metric or the root coordinates rescales the arguments and the Laplacian consistently; the convention must be fixed before comparing numerical eigenvalues.

## 3. Radial Laplace–Beltrami operator

For a \(K\)-invariant smooth function \(F(t_1,t_2)\), the radial part of the Laplace–Beltrami operator is
\[
\boxed{
\Delta_{\rm rad}F
=J^{-1}\left[
\partial_{t_1}(J\,\partial_{t_1}F)
+\partial_{t_2}(J\,\partial_{t_2}F)
\right].
}
\]
Equivalently, in the chosen root-coordinate normalization,
\[
\begin{aligned}
\Delta_{\rm rad}={}&\partial_{t_1}^2+\partial_{t_2}^2\\
&+\big[\coth(t_1-t_2)+\coth(t_1+t_2)+3\coth t_1\big]\partial_{t_1}\\
&+\big[-\coth(t_1-t_2)+\coth(t_1+t_2)+3\coth t_2\big]\partial_{t_2}.
\end{aligned}
\]
The sign convention for the nonnegative operator is \(L=-\Delta_{\rm rad}\).

This is the first concrete spectral object in the proposed Wyler–Pellis bridge. It is rank two and carries the restricted-root multiplicities \(1,1,3,3\).

## 4. Why it is not yet the Pellis radial equation

Pellis's Euclidean shell construction, with decreasing radii
\[
R_n=R_0\varphi^{-n},\qquad
d_n=R_n-R_{n+1}=R_0\varphi^{-(n+2)},
\]
has a one-dimensional radial \(\ell=0\) Dirichlet problem on each shell:
\[
-u''(r)=k^2u(r),\qquad
u(R_{n+1})=u(R_n)=0,
\]
after the standard three-dimensional substitution \(u(r)=r f(r)\). Its wave numbers are
\[
k_{n,q}=\frac{q\pi}{d_n}
=\frac{q\pi\varphi^{n+2}}{R_0},\qquad q=1,2,\ldots.
\]
These are discrete because each shell is a bounded interval with two Dirichlet endpoints.

By contrast, \(X=SO_0(2,5)/(SO(2)\times SO(5))\) is noncompact. Its invariant Laplacian on the complete domain is not the same bounded-interval Dirichlet problem. A discrete spectrum requires an additional choice, for example a compact truncation with a specified boundary condition or a compact quotient. One must not compare the Pellis \(k_{n,q}\) directly with an unspecified “D5 eigenvalue”.

Also, a rank-two radial function depends on \((t_1,t_2)\). Setting \(t_2=0\) is not a harmless reduction: it lies on a Weyl-chamber wall where the polar density vanishes. A one-dimensional restriction along a generic ray \(t_2=\eta t_1\), \(0<\eta<1\), is possible as a geometric probe, but it is not automatically an invariant one-dimensional operator. A valid reduction must derive the induced metric, measure, and transverse-mode condition.

## 5. The mathematically honest bridge

There are three possible comparison programmes. They must remain separate until one is constructed.

### A. Geodesic-ray probe (exploratory)

Choose a ray \(t=s v\) in the open Weyl chamber, \(v_1>v_2>0\). Restrict the invariant metric to that geodesic and calculate the induced one-dimensional operator. This gives a radial profile along a selected geodesic, but not the full \(K\)-invariant spectral problem. Any resulting one-dimensional spectrum depends on the ray and endpoint prescription.

### B. Transverse-mode reduction (stronger)

Seek separated solutions of the form
\[
F(t_1,t_2)=u(s)\,\psi_\perp(y),
\]
in coordinates adapted to a chosen ray and transverse direction. Project the rank-two operator onto a specified transverse eigenmode. Derive the effective one-dimensional measure and potential rather than guessing them. This is the appropriate route if a genuine shell-like Sturm–Liouville problem is desired.

### C. Compact truncation (discrete spectral comparison)

Choose a \(K\)-invariant compact domain \(\Omega_T\subset X\), such as a geodesic-radius truncation in the Weyl chamber, and impose Dirichlet or another explicitly stated self-adjoint boundary condition. Compute its discrete eigenvalues and heat trace. Compare dimensionless ratios with the Pellis shell ratios, not raw eigenvalues with arbitrary scale.

Programme C is the cleanest way to compare discrete spectra, but it introduces a truncation geometry and boundary data not present in the bare Wyler volume formula.

## 6. What should be tested before connecting to Q6

The finite Q6 operator should not be chosen to imitate the D5 result. Freeze an existing, independently defined Q6 operator \(A_{Q6}\), then compute:
- its characteristic and minimal polynomials;
- eigenvalue multiplicities and symmetry sectors;
- \(\mathrm{Tr}(e^{-tA_{Q6}})\);
- the commutant of the symmetry action;
- stability under the relevant Q6 subspace/quotient decomposition.

Only after the Cartan truncation and the Q6 operator are fixed should one compare normalized heat traces or spectral ratios. A finite 64-state spectrum cannot by itself establish convergence to a noncompact continuum operator; that requires a refinement family and an explicit convergence theorem.

## 7. Exact and open statements

**EXACT, with the stated symmetric-space normalization**
- \(X=SO_0(2,5)/(SO(2)\times SO(5))\), rank two.
- Restricted root system \(B_2\), multiplicities \(1,1,3,3\).
- \(\rho=(5/2)e_1+(3/2)e_2\).
- Radial Jacobian and divergence-form radial Laplacian displayed above.

**CONDITIONAL**
- Pellis shell wave numbers, under decreasing radii and two Dirichlet endpoints.
- Any one-dimensional reduction of the D5 radial operator, once its ray/transverse mode/truncation is specified.

**OPEN**
- A canonical map from the D5 rank-two radial problem to the Pellis one-dimensional shell problem.
- A common self-adjoint spectral problem with matching boundary data.
- An intertwiner or convergence theorem from that problem to a Q6 operator.
- Any physical derivation of the fine-structure constant from this comparison.

## 8. Literature anchors

1. M. Xiao, “Bergman-Harmonic Functions on Classical Domains,” *International Mathematics Research Notices* (2021), 17220 ff. Defines \(D_m^{IV}\), its rank-two boundary stratification, Bergman/Hua operators and their relation to the Bergman metric.
2. O. Biquard and T. Delcroix, “Ricci flat Kähler metrics on rank two complex symmetric spaces,” *Journal de l'École polytechnique — Mathématiques* **6** (2019), 169–198. The table of rank-two symmetric spaces records the \(BDI\) family \(SO_r/S(O_2\times O_{r-2})\) and its restricted-root data.
3. S. Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Academic Press (1978). General Cartan decomposition, restricted roots, polar density and radial Laplacian.
4. S. Helgason, *Groups and Geometric Analysis*, Academic Press (1984). Spherical functions and invariant differential operators on noncompact symmetric spaces.
5. S. Pellis, “Fine-Structure Constant via the Golden Spheres Resonance,” SSRN 5473588 (2025), DOI 10.2139/ssrn.5473588; the source-level corrections and shell boundary-value audit are recorded in the parent Pellis files in this repository.

## 9. Bottom line

The D5 side now has an explicit rank-two radial differential operator, not merely a volume formula or a Hua polynomial. It cannot be collapsed to Pellis's one-dimensional shell equation without an additional reduction. The next valid calculation is either (i) a specified geodesic/transverse-mode reduction, or (ii) a compact Dirichlet truncation and its discrete spectrum. Only then is a spectral comparison with Pellis meaningful; Q6 comes after that, through a frozen operator and a proved intertwining or convergence statement.
