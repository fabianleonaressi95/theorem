# PSU–Anti-Twin: TEGR field equations and the lapse reconstruction gate

Date: 2026-12-10

**Scope/status:** EXACT_CERTIFICATE for the Einstein tensor of the stated diagonal \(3+1\) ansatz and the resulting source constraints in TEGR (standard GR-equivalent convention \(G^\mu{}_\nu=8\pi G T^\mu{}_\nu\)); CONDITIONAL for treating the chosen radial scale factors as the physical PSU geometry; OPEN for a constitutive matter action/current that closes the lapse equation.

This note does not invent a PSU equation of state. It separates what the geometry forces from what must come from the physical source model.

## 1. Metric and logarithmic rates

Use
\[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\]
with
\[
H_1=c_1r,\quad H_2=c_2(R+r),\quad
r(l)=\sqrt{r_0^2+l^2},\quad r_0,R,c_1,c_2>0.
\]
Define
\[
A=N'/N,\qquad B=H_1'/H_1=l/r^2,\qquad
C=H_2'/H_2=l/[r(R+r)].
\]

**Correction to the preceding T2 note:** the pulled-back profile
\[
a_3=Rr'/[r(R+r)]
\]
is not the logarithmic derivative of \(H_1/H_2\). The latter is
\[
\frac d{dl}\log(H_1/H_2)=B-C
=\frac{Rr'}{r^2(R+r)}.
\]
These differ by a factor \(r\). The algebraic identity \(A_1=A_2+A_3\) among the original inverse-length profiles remains true, but it does not identify \(A_3\) with the relative logarithmic rate for the scale factors \(H_1=c_1r,\ H_2=c_2(R+r)\). They must not be conflated.

## 2. Exact Einstein tensor

For the diagonal metric above, the mixed Einstein tensor is
\[
G^t{}_t=B'+B^2+C'+C^2+BC,
\]
\[
G^l{}_l=A(B+C)+BC,
\]
\[
G^x{}_x=A'+A^2+C'+C^2+AC,
\]
\[
G^y{}_y=A'+A^2+B'+B^2+AB.
\]
These expressions are generated from the Levi-Civita Christoffel symbols and checked symbolically.

TEGR is dynamically equivalent to GR up to the usual boundary term. In the convention
\[
G^\mu{}_\nu=8\pi G\,T^\mu{}_\nu,\qquad
T^\mu{}_\nu=\operatorname{diag}(-\rho,p_l,p_x,p_y),
\]
the required source is
\[
-8\pi G\rho=G^t{}_t,\quad
8\pi Gp_l=G^l{}_l,\quad
8\pi Gp_x=G^x{}_x,\quad
8\pi Gp_y=G^y{}_y.
\]

## 3. Exact obstruction to vacuum

For the selected scale factors,
\[
B'+B^2=\frac{H_1''}{H_1}=\frac{r_0^2}{r^4},
\qquad
C'+C^2=\frac{H_2''}{H_2}=\frac{r_0^2}{r^3(R+r)},
\]
\[
BC=\frac{l^2}{r^3(R+r)}.
\]
Since \(r^2=r_0^2+l^2\),
\[
\boxed{G^t{}_t=\frac{r_0^2}{r^4}+\frac1{r(R+r)}>0.}
\]
Crucially, this component is independent of \(N(l)\). Thus no choice of lapse can make this metric a vacuum solution of TEGR/GR. In the stated stress convention it requires
\[
\boxed{\rho(l)=-\frac1{8\pi G}
\left(\frac{r_0^2}{r(l)^4}+\frac1{r(l)(R+r(l))}\right)<0.}
\]
At the throat,
\[
\rho(0)=-\frac1{8\pi G}
\left(\frac1{r_0^2}+\frac1{r_0(R+r_0)}\right).
\]
This is an exact geometric source requirement for this ansatz, not a claim that the PSU matter theory has already supplied such a stress tensor.

## 4. Lapse reconstruction from radial pressure

The radial equation gives
\[
8\pi Gp_l=A(B+C)+BC.
\]
Away from the throat (\(l\ne0\)),
\[
\boxed{A(l)=\frac{8\pi Gp_l(l)-B(l)C(l)}{B(l)+C(l)}.}
\]
Then
\[
\boxed{N(l)=N_0\exp\left(\int_0^l A(s)\,ds\right)}
\]
provided the source pressure makes the integral regular and \(N_0>0\).

At the reflection-symmetric throat \(B(0)=C(0)=0\). A smooth even lapse has \(A(0)=0\). Therefore a smooth even radial pressure must at least satisfy \(p_l(0)=0\); its higher-order behavior must make the quotient above extend smoothly through \(l=0\). The metric alone does not determine \(p_l\), so it does not determine \(N\).

The remaining pressure equations must agree with the same matter model. Covariant conservation gives
\[
p_l'+A(\rho+p_l)+B(p_l-p_x)+C(p_l-p_y)=0.
\]
This is a consistency identity, not an independent constitutive law.

## 5. What is required to close the PSU dynamics

To turn the reconstruction into a predictive solution, the PSU–Anti-Twin model must provide at least one of:
1. a matter/teleparallel action \(S_{\rm PSU}[e,\Psi]\), including its fields \(\Psi\), from which \(T^\mu{}_\nu\) is varied;
2. a constitutive relation for \(p_l,p_x,p_y\) and \(\rho\), plus the PSU current conservation law and its coupling to the tetrad;
3. a derived nonlocal stress tensor from the specified Frolov/Jusufi Green operator, with domain, measure, and both-end/throat boundary conditions fixed.

Until one is supplied, the exact output is the required stress tensor and a conditional lapse reconstruction—not a solved physical lapse. The two-ended Frolov lapse matching remains an additional boundary condition; it cannot replace the missing bulk source equations.

## 6. Reproducibility and status

Run:
- python scripts/audit_psu_tegr_field_equations.py
- python -m unittest tests.test_psu_tegr_field_equations

| Result | Status |
|---|---|
| General mixed Einstein tensor for the \(3+1\) diagonal ansatz | EXACT_CERTIFICATE |
| \(G^t{}_t=r_0^2/r^4+1/[r(R+r)]\) for the chosen \(H_1,H_2\) | EXACT_CERTIFICATE |
| No-vacuum conclusion and required negative \(\rho\) in the stated convention | EXACT_CERTIFICATE |
| Lapse reconstruction from a supplied \(p_l(l)\) | CONDITIONAL |
| PSU matter action/equation of state and actual \(N(l)\) | OPEN |
| Frolov nonlocal stress and Green boundary data | OPEN |
