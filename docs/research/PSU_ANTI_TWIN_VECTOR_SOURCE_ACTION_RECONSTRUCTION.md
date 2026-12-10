# Exact matter-action reconstruction of the ultrastatic PSU T² source

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the displayed solution of the scalar and two vector Euler–Lagrange equations and for all four Einstein-source components. **OPEN** for identifying this engineered effective action with the microscopic PSU–Anti-Twin theory. The two vector sectors have explicitly wrong-sign (phantom) Maxwell kinetic terms.

## 1. Target geometry and source

Take
\[
ds^2=-dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\quad r=\sqrt{r_0^2+l^2},
\quad H_1=c_1r,\quad H_2=c_2(R+r),
\]
with (r_0,R,c_1,c_2,\kappa>0). The exact effective source required by Einstein-equivalent TEGR is
\[
\begin{aligned}
\kappa\rho&=-r_0^2/r^4-1/[r(R+r)],\\
\kappa p_l&=l^2/[r^3(R+r)],\\
\kappa p_x&=r_0^2/[r^3(R+r)],\\
\kappa p_y&=r_0^2/r^4.
\end{aligned}
\]

## 2. Matter action

Introduce a canonical real scalar (phi) and two Abelian fields (A^{(x)},A^{(y)}), with (F^{(i)}=dA^{(i)}):
\[
\boxed{
S_m=\int d^4x\,e\left[
-\frac12(\partial\phi)^2-V(\phi)
+\frac14 f_x(\phi)F^{(x)}_{\mu\nu}F_{(x)}^{\mu\nu}
+\frac14 f_y(\phi)F^{(y)}_{\mu\nu}F_{(y)}^{\mu\nu}
\right].
}
\]
The plus signs in front of both (f_iF_i^2/4) are the opposite of healthy Maxwell theory for signature ((-+++)). Thus both vector sectors are phantom. This is not hidden: the exotic radial null stress is carried by ghost gauge fields.

Define the inverse radial map
\[
r(\phi)=R\sinh^2\left(\sqrt{\kappa/8}\,\phi\right),
\]
and the background scalar
\[
\phi(l)=2\sqrt{2/\kappa}\,
\operatorname{arsinh}\sqrt{r(l)/R}.
\]
Then
\[
\phi'^2=\frac{2l^2}{\kappa r^3(R+r)}.
\]
The potential and positive gauge-kinetic functions along the solution are
\[
\boxed{
V(\phi)=-\frac{Rr_0^2+2r^3}{2\kappa r^4(R+r)},\quad
f_x(\phi)=\frac{\kappa r^4}{c_2^2(R+r)(Rr_0^2+r^3)},\quad
f_y(\phi)=\frac{\kappa(R+r)}{c_1^2r},
}
\]
where every (r) on the right means (r(\phi)). For (r\ge r_0>0), (R>0), both (f_i) are strictly positive.

## 3. Exact vector profiles and gauge equations

Choose the radial fluxes
\[
F^{(x)}_{lx}=\frac{c_1c_2(Rr_0^2+r^3)}{\kappa r^3},
\qquad
F^{(y)}_{ly}=\frac{c_1c_2}{\kappa},
\]
with all other independent components zero. The two Maxwell equations reduce to first integrals
\[
f_x\frac{H_2}{H_1}F^{(x)}_{lx}=1,
\qquad
f_y\frac{H_1}{H_2}F^{(y)}_{ly}=1,
\]
which hold identically. Thus these are actual source-free gauge-field solutions for the scalar-dependent couplings, not merely stress-tensor labels.

## 4. Stress tensor: all four components

Set
\[
q_x=\frac{f_x(F^{(x)}_{lx})^2}{2H_1^2}
=\frac{Rr_0^2+r^3}{2\kappa r^4(R+r)},\qquad
q_y=\frac{f_y(F^{(y)}_{ly})^2}{2H_2^2}
=\frac1{2\kappa r(R+r)}.
\]
The orthonormal stress components from the action are
\[
\begin{aligned}
\rho&=\tfrac12\phi'^2+V-q_x-q_y,\\
p_l&=\tfrac12\phi'^2-V-q_x-q_y,\\
p_x&=-\tfrac12\phi'^2-V-q_x+q_y,\\
p_y&=-\tfrac12\phi'^2-V+q_x-q_y.
\end{aligned}
\]
Substitution gives exactly the four target components in Section 1. The audit checks each residual symbolically and obtains zero.

## 5. Scalar Euler–Lagrange equation and conservation

The scalar equation is
\[
\Box\phi-V_{,\phi}
+\frac14 f_{x,\phi}(F^{(x)})^2
+\frac14 f_{y,\phi}(F^{(y)})^2=0.
\]
With (Box\phi=\phi''+(a+b)\phi'), (a=H_1'/H_1), (b=H_2'/H_2), the exact profile above satisfies this equation identically. The radial conservation identity
\[
p_l'+a(p_l-p_x)+b(p_l-p_y)=0
\]
is also independently verified.

## 6. Interpretation and limits

This is stronger than an algebraic decomposition of the stress tensor: the scalar equation, both gauge equations, and all four stress components are simultaneously satisfied by an explicit local action. Nevertheless, it is an inverse-engineered effective source. The phantom vector kinetic terms signal instability/negative-energy degrees of freedom; this action is not a healthy matter completion and is not claimed to be the microscopic PSU–Anti-Twin action. It demonstrates precisely what a local anisotropic source capable of supporting the geometry must look like in one two-flux realization.

A physical PSU theory must derive, rather than postulate, the two effective flux sectors and explain their wrong-sign contribution or replace them with a stable mechanism. Any proposed replacement must still reproduce all four stress components and the two-ended boundary conditions.

## 7. Reproducibility

Run:
```bash
python scripts/audit_psu_anti_twin_vector_source_action.py
python -m unittest tests.test_psu_anti_twin_vector_source_action
```

| Claim | Status |
|---|---|
| Two gauge first integrals | `EXACT_CERTIFICATE` |
| Scalar Euler–Lagrange equation | `EXACT_CERTIFICATE` |
| Four Einstein-source components | `EXACT_CERTIFICATE` |
| Radial conservation | `EXACT_CERTIFICATE` |
| Healthy/stable matter completion | `OPEN` (the displayed vectors are phantom) |
| Microscopic PSU–Anti-Twin identification | `OPEN` |
