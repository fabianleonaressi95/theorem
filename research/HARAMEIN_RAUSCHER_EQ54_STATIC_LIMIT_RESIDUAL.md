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

No claim of a full Haramein–Rauscher solution or refutation is made.
