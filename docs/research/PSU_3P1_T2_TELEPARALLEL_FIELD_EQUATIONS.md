# PSU–Anti-Twin: exact 3+1D T2 teleparallel field equations

Date: 2026-12-10

**Status:** \`EXACT_CERTIFICATE\` for the Einstein tensor of the stated metric, its rate-form equations, and the throat source constraints. \`OPEN\` for a physical lapse solution because no PSU–Anti-Twin matter action or stress tensor has been specified.

## 1. Metric and conventions

Use the 3+1D metric
\[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\]
with \(N,H_1,H_2>0\). Define
\[
A=N'/N,\qquad a=H_1'/H_1,\qquad b=H_2'/H_2,
\]
and \(X=A'+A^2\), \(Y=a'+a^2\), \(Z=b'+b^2\). We use signature \((-+++)\) and the TEGR normalization dynamically equivalent to
\[
G_{\hat a\hat b}=\kappa T_{\hat a\hat b},\qquad \kappa=8\pi G_N>0.
\]
A cosmological constant or a different action normalization must be included explicitly; neither is silently absorbed into the source.

## 2. Einstein tensor, derived directly

The audit constructs coordinate Christoffel symbols, the Ricci tensor, scalar curvature, and Einstein tensor from the metric, then converts to the orthonormal frame. It independently checks:
\[
\boxed{
\begin{aligned}
G_{\hat0\hat0}&=-(Y+Z+ab),\\
G_{\hat1\hat1}&=A(a+b)+ab,\\
G_{\hat2\hat2}&=Ab+X+Z,\\
G_{\hat3\hat3}&=Aa+X+Y.
\end{aligned}}
\]
For \(T_{\hat a\hat b}=\operatorname{diag}(\rho,p_l,p_x,p_y)\), the equations are
\[
\begin{aligned}
\kappa\rho&=-(a'+b'+a^2+b^2+ab),\\
\kappa p_l&=A(a+b)+ab,\\
\kappa p_x&=A'+A^2+b'+b^2+Ab,\\
\kappa p_y&=A'+A^2+a'+a^2+Aa.
\end{aligned}
\]

## 3. What determines the lapse

Away from \(a+b=0\), the radial equation gives
\[
\boxed{A=\frac{N'}N=\frac{\kappa p_l-ab}{a+b}.}
\]
If \(p_l(l)\) is supplied by a matter model and the quotient is regular, then
\[
N(l)=N(l_*)\exp\left(\int_{l_*}^{l}
\frac{\kappa p_l(s)-a(s)b(s)}{a(s)+b(s)}\,ds\right).
\]
This is a conditional reconstruction, not yet a PSU solution: \(p_l\) is unknown until the PSU/Anti-Twin matter action and its field equations are specified. The two torus equations and the energy equation are consistency conditions. The source must also obey covariant conservation (the contracted Bianchi identity).

At \(a+b=0\), division is invalid. The undivided radial equation must be imposed. In particular this degeneracy occurs at the symmetric throat, where the radial equation cannot determine \(A\).

## 4. Exact throat source constraint

For
\[
r(l)=\sqrt{r_0^2+l^2},\qquad H_1=c_1r,\qquad H_2=c_2(R+r),
\]
we have
\[
a=\frac{l}{r_0^2+l^2},\quad
b=\frac{l}{r(R+r)},\quad
a(0)=b(0)=0,
\]
\[
a'(0)=\frac1{r_0^2},\qquad
b'(0)=\frac1{r_0(R+r_0)}.
\]
For a smooth even positive lapse, \(A(0)=0\) and \(X(0)=N''(0)/N(0)\). Hence
\[
\boxed{
\begin{aligned}
\kappa\rho(0)&=-\frac1{r_0^2}-\frac1{r_0(R+r_0)}
=-\frac{R+2r_0}{r_0^2(R+r_0)}<0,\\
\kappa p_l(0)&=0,\\
\kappa p_x(0)&=\frac{N''(0)}{N(0)}+\frac1{r_0(R+r_0)},\\
\kappa p_y(0)&=\frac{N''(0)}{N(0)}+\frac1{r_0^2}.
\end{aligned}}
\]
Thus
\[
\rho(0)+p_l(0)=\rho(0)<0.
\]
The radial NEC is necessarily violated at the throat for this metric ansatz in Einstein-equivalent TEGR. This is a geometric source requirement; it does not prove that the proposed PSU–Anti-Twin matter sector supplies the required stress.

The two torus pressures must satisfy
\[
\kappa(p_x-p_y)(0)=\frac1{r_0(R+r_0)}-\frac1{r_0^2}.
\]
Once one of them is known, it fixes \(N''(0)/N(0)\); the other is a consistency check.

## 5. What is still needed

To obtain a physical \(N(l)\), rather than a family of source-reconstruction metrics, we still need:
1. the explicit PSU and Anti-Twin matter action, including exchange/coupling terms;
2. variation with respect to the tetrad and matter fields, yielding \(\rho,p_l,p_x,p_y\);
3. the precise teleparallel action normalization, boundary term, and any cosmological term;
4. asymptotic lapse normalization and throat matching/junction data;
5. conservation and regularity checks, especially at \(a+b=0\).

Until then the exact result is the geometric field-equation system plus a negative-throat-energy requirement—not a solved lapse or closed dynamical solution.

## 6. Reproducibility and status

\`\`\`bash
python scripts/audit_psu_3p1_t2_field_equations.py
python -m unittest tests.test_psu_3p1_t2_field_equations
\`\`\`

| Claim | Status |
|---|---|
| Einstein tensor from the stated metric | \`EXACT_CERTIFICATE\` |
| Four rate-form TEGR/Einstein equations | \`EXACT_CERTIFICATE\` |
| Radial lapse-rate formula where \(a+b\ne0\) | \`EXACT_CERTIFICATE\`, conditional on known \(p_l\) |
| Negative throat energy density and radial NEC violation | \`EXACT_CERTIFICATE\` for this ansatz |
| Physical matter action and stress tensor | \`OPEN\` |
| Unique physical \(N(l)\) | \`OPEN\` |
