# PSU–Anti-Twin: exact ultrastatic T² source reconstruction

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the effective stress tensor supporting the fixed T² geometry with constant lapse. **OPEN** for deriving this stress tensor from a PSU–Anti-Twin matter action.

## 1. Choice that closes the geometric lapse sector

Take the already specified metric
\[
ds^2=-N_0^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\qquad N_0>0,
\]
with
\[
r(l)=\sqrt{r_0^2+l^2},\qquad
H_1=c_1r,\qquad H_2=c_2(R+r),
\]
where \(r_0,R,c_1,c_2>0\). Set \(N_0=1\) by a global time normalization; the same normalization applies at both ends. This is an exact ultrastatic, reflection-symmetric two-ended geometry. No lapse profile is fitted.

Define \(\kappa=8\pi G_N\). Since \(A=N'/N=0\), the four Einstein-equivalent TEGR equations give the following exact effective source:
\[
\boxed{
\begin{aligned}
\kappa\rho(l)&=-\frac{r_0^2}{r^4}-\frac{1}{r(R+r)},\\
\kappa p_l(l)&=\frac{l^2}{r^3(R+r)},\\
\kappa p_x(l)&=\frac{r_0^2}{r^3(R+r)},\\
\kappa p_y(l)&=\frac{r_0^2}{r^4}.
\end{aligned}}
\]
These are not freely chosen equations of state. They are the unique diagonal orthonormal stress components required by this metric and the Einstein-equivalent TEGR field equations.

## 2. Exact conservation and energy condition

For this static diagonal source, the radial conservation equation is
\[
p_l'+a(p_l-p_x)+b(p_l-p_y)=0,
\quad
a=\frac{H_1'}{H_1}=\frac{l}{r^2},
\quad
b=\frac{H_2'}{H_2}=\frac{l}{r(R+r)}.
\]
Substitution of the four profiles above makes the left-hand side identically zero. This is an exact symbolic identity, not a numerical check.

The radial null projection is
\[
\boxed{
\kappa(\rho+p_l)
=-\frac{r_0^2(R+2r)}{r^4(R+r)}<0
}
\]
for all finite \(l\). Thus the source is necessarily exotic in the radial null direction; the ultrastatic choice does not evade the throat obstruction. It makes the required source explicit.

At the throat:
\[
\begin{aligned}
\kappa\rho(0)&=-\frac1{r_0^2}-\frac1{r_0(R+r_0)},&
\kappa p_l(0)&=0,\\
\kappa p_x(0)&=\frac1{r_0(R+r_0)},&
\kappa p_y(0)&=\frac1{r_0^2}.
\end{aligned}
\]
In particular, the two torus pressures are unequal for \(R>0\). A single minimally coupled radial scalar with equal transverse pressures cannot reproduce this source without additional anisotropic structure.

## 3. Interpretation and limitation

This closes the **geometric field equations** by an exact conserved anisotropic effective source. It does **not** derive a PSU–Anti-Twin Lagrangian, identify its degrees of freedom, or prove that the PSU/Anti-Twin exchange dynamics generates these stresses. Those are separate physical tasks.

The next legitimate microphysical step is to construct a matter sector with (i) negative radial null projection, (ii) unequal transverse pressures, and (iii) a conserved stress tensor, then vary its action with respect to the tetrad and compare all four components—not merely fit \(\rho\).

## 4. Reproducibility

Run:
```bash
python scripts/audit_psu_3p1_t2_ultrastatic_source.py
python -m unittest tests.test_psu_3p1_t2_ultrastatic_source
```

| Claim | Status |
|---|---|
| Constant-lapse two-ended metric | `EXACT_CERTIFICATE` |
| Four effective stress profiles | `EXACT_CERTIFICATE` |
| Radial covariant conservation | `EXACT_CERTIFICATE` |
| Strict radial NEC violation | `EXACT_CERTIFICATE` |
| PSU–Anti-Twin microscopic action producing this source | `OPEN` |
