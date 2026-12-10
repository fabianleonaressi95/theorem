# PSU–Anti-Twin: exact 3+1D T2 teleparallel field equations

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the Einstein tensor, global density identity, radial-NEC factorization, and throat constraints of the stated metric. `OPEN` for a physical lapse solution because no PSU–Anti-Twin matter action or stress tensor has been specified.

## 1. Metric and conventions

Use
\[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\]
with (N,H_1,H_2>0). Define
\[
A=N'/N,\qquad a=H_1'/H_1,\qquad b=H_2'/H_2,
\]
and (X=A'+A^2), (Y=a'+a^2), (Z=b'+b^2). We use signature ((-+++)) and Einstein-equivalent TEGR normalization
\[
G_{\hat a\hat b}=\kappa T_{\hat a\hat b},\qquad \kappa=8\pi G_N>0.
\]

## 2. Exact Einstein tensor and field equations

The audit constructs Christoffels, Ricci, scalar curvature and Einstein tensor directly from the metric, then checks the orthonormal components:
\[
\boxed{
\begin{aligned}
G_{\hat0\hat0}&=-(Y+Z+ab),\\
G_{\hat1\hat1}&=A(a+b)+ab,\\
G_{\hat2\hat2}&=Ab+X+Z,\\
G_{\hat3\hat3}&=Aa+X+Y.
\end{aligned}}
\]
Thus for (T_{\hat a\hat b}=\operatorname{diag}(\rho,p_l,p_x,p_y)):
\[
\begin{aligned}
\kappa\rho&=-(a'+b'+a^2+b^2+ab),\\
\kappa p_l&=A(a+b)+ab,\\
\kappa p_x&=A'+A^2+b'+b^2+Ab,\\
\kappa p_y&=A'+A^2+a'+a^2+Aa.
\end{aligned}
\]

## 3. Global density theorem

For (r(l)=\sqrt{r_0^2+l^2}), (H_1=c_1r), (H_2=c_2(R+r)), with (r_0,R,c_1,c_2>0):
\[
a=\frac{l}{r^2},\qquad b=\frac{l}{r(R+r)}.
\]
The identities
\[
a'+a^2=\frac{r_0^2}{r^4},\qquad
b'+b^2=\frac{r_0^2}{r^3(R+r)},\qquad
ab=\frac{l^2}{r^3(R+r)}
\]
give
\[
\boxed{
\kappa\rho(l)=-
\left(\frac{r_0^2}{r(l)^4}
+\frac{1}{r(l)(R+r(l))}\right)<0
\quad\text{for every finite }l.
}
\]
This is independent of (N(l)). It is therefore impossible to obtain a vacuum solution for this fixed spatial geometry by adjusting the lapse. Any source supporting it must have negative energy density in the static orthonormal frame everywhere at finite (l).

## 4. Radial NEC: exact factorization and lapse threshold

Adding the radial pressure cancels the (ab) term:
\[
\kappa(\rho+p_l)
=A(a+b)-(a'+a^2)-(b'+b^2).
\]
Since
\[
a+b=\frac{l(R+2r)}{r^2(R+r)},\qquad
\frac{(a'+a^2)+(b'+b^2)}{a+b}
=\frac{r_0^2}{lr^2}\quad(l\ne0),
\]
we obtain the exact factorization
\[
\boxed{
\kappa(\rho+p_l)=
(a+b)\left(\frac{N'}N-\frac{r_0^2}{l(r_0^2+l^2)}\right),
\quad l\ne0.
}
\]
Consequently radial NEC satisfaction requires
\[
\frac{N'}N\ge\frac{r_0^2}{l(r_0^2+l^2)}
\quad(l>0),
\qquad
\frac{N'}N\le\frac{r_0^2}{l(r_0^2+l^2)}
\quad(l<0).
\]
For a smooth positive even lapse, (N'/N) is finite near the throat, whereas the threshold behaves as (1/l). The radial NEC is therefore violated not only at (l=0), but throughout some punctured neighborhood on both sides of the throat. This conclusion requires smoothness and positivity of the lapse; no matter equation of state has been assumed.

## 5. Lapse equation and throat constraints

Away from (a+b=0), the radial field equation gives
\[
\frac{N'}N=\frac{\kappa p_l-ab}{a+b}.
\]
At the symmetric throat division is invalid. For a smooth even lapse:
\[
\boxed{
\begin{aligned}
\kappa\rho(0)&=-\frac{R+2r_0}{r_0^2(R+r_0)}<0,\\
\kappa p_l(0)&=0,\\
\kappa p_x(0)&=\frac{N''(0)}{N(0)}+\frac1{r_0(R+r_0)},\\
\kappa p_y(0)&=\frac{N''(0)}{N(0)}+\frac1{r_0^2}.
\end{aligned}}
\]
The torus pressures obey
\[
\kappa(p_x-p_y)(0)=\frac1{r_0(R+r_0)}-\frac1{r_0^2}.
\]

## 6. What remains open

A physical (N(l)) still requires the PSU–Anti-Twin matter action and its variation, which must produce all four stresses consistently and satisfy covariant conservation. Boundary normalization at both ends and throat regularity must then be imposed. The exact geometric source reconstruction is not itself a derived PSU matter model.

## 7. Reproducibility and status

Run:
```bash
python scripts/audit_psu_3p1_t2_field_equations.py
python -m unittest tests.test_psu_3p1_t2_field_equations
```

| Claim | Status |
|---|---|
| Einstein tensor from the metric | `EXACT_CERTIFICATE` |
| Global negative-density identity | `EXACT_CERTIFICATE` |
| Radial NEC factorization and lapse threshold | `EXACT_CERTIFICATE` |
| NEC violation near throat for smooth positive even lapse | `PROVED` under stated regularity assumptions |
| PSU–Anti-Twin matter action and stress tensor | `OPEN` |
| Unique physical (N(l)) | `OPEN` |
