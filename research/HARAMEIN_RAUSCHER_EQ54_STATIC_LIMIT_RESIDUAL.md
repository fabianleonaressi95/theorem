# Haramein–Rauscher equation (54): static-limit Einstein residual

Date: 2026-12-04

This follow-up turns the first controlled geometric test proposed in the
image-level audit into a reproducible symbolic calculation.

## Metric slice tested

Start from the corrected source transcription of equation (54), with
\[
\rho^2=r^2+a^2\cos^2\theta,\qquad
\Delta=r^2-2mr+a^2+q^2,
\]
and radial correction
\[
\delta g_{rr}=\frac{\pi\ell^2Wr^4\Theta\cos^2\theta}{2mR}.
\]

Take the strict static, uncharged limit \(a=q=0\), and abbreviate the
constant prefactor by
\[
C=\frac{\pi\ell^2W\Theta}{2mR}.
\]
The metric tested is therefore
\[
ds^2=-f(r)dt^2+
\left(f(r)^{-1}+Cr^4\cos^2\theta\right)dr^2
+r^2d\theta^2+r^2\sin^2\theta d\phi^2,
\qquad f(r)=1-\frac{2m}{r}.
\]

The script at scripts/audit_haramein_eq54_static_limit_residual.py constructs
the Levi-Civita connection, Ricci tensor, scalar curvature and Einstein
tensor directly from this metric using exact SymPy expressions.

## Required gates

1. **Baseline:** at \(C=0\), every component of \(G_{\mu\nu}\) must vanish
   identically, recovering vacuum Schwarzschild.
2. **Deformation:** at the declared regular sample point
   \(m=1, r=8, \theta=\pi/3, C=1/1000\), at least one component of
   \(G_{\mu\nu}\) must be nonzero.
3. CI prints the nonzero components at that sample point. This is a
   reproducible component-level witness, not a proof about all parameter
   values or all radii.

## Recorded CI result

GitHub Actions run [47384586475](https://github.com/fabianleonaressi95/theorem/actions/runs/47384586475)
completed successfully on 2026-12-04. The exact baseline gate passed, and the
deformed metric produced the following nonzero covariant Einstein-tensor
components at the declared sample point:

| Component | Numerical value |
|---|---:|
| \\(G_{tt}\\) | 0.0159913034131160 |
| \\(G_{rr}\\) | -0.0160000000000000 |
| \\(G_{r\\theta}\\) | -0.109722675592599 |
| \\(G_{\\theta\\theta}\\) | -0.900186318871440 |
| \\(G_{\\phi\\phi}\\) | -0.122325505210786 |

These are pointwise values for the stated parameter choice, not closed-form
expressions or a global statement. In particular, the nonzero
\\(G_{r\\theta}\\) component is consistent with the explicit
\\(\\theta\\)-dependence of the added radial metric coefficient.

The same run (updated script, run
[47384882255](https://github.com/fabianleonaressi95/theorem/actions/runs/47384882255))
also emitted the exact factored component functions. Define
\\[
D=1+C r^3(r-2m)\\cos^2\\theta.
\\]
The independent nonzero components are
\\[
G_{tt}=\\frac{C(r-2m)^2}{rD^2}
\\left[
-6Cmr^4\\cos^4\\theta+3Cr^5\\cos^4\\theta
-6m\\cos^2\\theta-r\\sin^2\\theta+7r\\cos^2\\theta
\\right],
\\]
\\[
G_{rr}=-Cr^2\\cos^2\\theta,
\\qquad
G_{r\\theta}=-\\frac{Cr^2(r-m)\\sin\\theta\\cos\\theta}{D},
\\]
\\[
\\begin{aligned}
G_{\\theta\\theta}=-\\frac{Cr^2\\cos^2\\theta}{D^2}
\\bigl[&
4Cm^2r^4\\cos^2\\theta-4Cmr^5\\cos^2\\theta
+Cr^6\\cos^2\\theta\\\\
&+3m^2-7mr+3r^2
\\bigr],
\\end{aligned}
\\]
\\[
\\begin{aligned}
G_{\\phi\\phi}=-\\frac{Cr^2\\sin^2\\theta}{D^2}
\\bigl[&
4Cm^2r^4\\cos^4\\theta-4Cmr^5\\cos^4\\theta
+Cr^6\\cos^4\\theta+3m^2\\cos^2\\theta\\\\
&+2mr\\sin^2\\theta-7mr\\cos^2\\theta
-r^2\\sin^2\\theta+3r^2\\cos^2\\theta
\\bigr].
\\end{aligned}
\\]
All remaining components vanish in this coordinate basis, apart from
symmetry \\(G_{\\theta r}=G_{r\\theta}\\). These formulae are the
Levi-Civita Einstein tensor of this static metric, not the complete
Haramein–Rauscher field-equation residual.

## Interpretation and limits

A nonzero Levi-Civita Einstein tensor shows that the deformed metric is not
vacuum Schwarzschild in ordinary GR. It does **not** by itself refute the
Haramein–Rauscher proposal: their modified equation includes torsion/source
terms, and this calculation does not supply or evaluate
\(T_{\mu\nu}\), \(\tau_{\mu\nu}\), an independent connection, or the
Maxwell field.

The full residual
\[
\mathcal E_{\mu\nu}
=G_{\mu\nu}+\Lambda g_{\mu\nu}
-KT_{\mu\nu}-\kappa\tau_{\mu\nu}
\]
remains **OPEN** until those source fields, conventions, and constitutive
relations are specified. The rotating/charged case \((a,q)\ne(0,0)\),
Maxwell equations, Bianchi/Noether compatibility, dimensional assignments,
and horizon/axis regularity are not tested here.

## Static-horizon coordinate check

The same CI script changes to ingoing Eddington–Finkelstein time
\\(v=t+r_*\\), with \\(dr_*/dr=f^{-1}\\). The metric becomes
\\[
ds^2=-f,dv^2+2,dv,dr
+Cr^4\\cos^2\\theta,dr^2
+r^2d\\theta^2+r^2\\sin^2\\theta d\\phi^2.
\\]
Its determinant is
\\[
\\det g_{EF}
=-\\left(1+fCr^4\\cos^2\\theta\\right)r^4\\sin^2\\theta,
\\]
so at \\(r=2m\\) it is
\\(-16m^4\\sin^2\\theta\\), finite and nonzero for
\\(0<\\theta<\\pi\\). CI run
[47385143985](https://github.com/fabianleonaressi95/theorem/actions/runs/47385143985)
passes this check. This establishes regularity of this coordinate chart at
the static horizon away from the polar coordinate axis; it does not establish
global regularity, geodesic completeness, or traversability.

No claim of a full Haramein–Rauscher solution or refutation is made.
