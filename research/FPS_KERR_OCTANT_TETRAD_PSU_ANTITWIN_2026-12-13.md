# FPS Kerr–Schild angular shift, tetrad, and PSU–Anti-Twin cap pullback

**Status: EXACT_CERTIFICATE for the algebraic angular shift, Kerr limit, Kerr–Schild coframe, and opposite-spin cap pullback. OPEN for full nonlocal field equations, a PSU throat solution, and physical 49-mode dynamics.**

## 1. The actual FPS metric

Frolov–Pinedo Soto use coordinates (t,r,y,phi), with
\[
y=a\cos\theta,\quad \Sigma=r^2+y^2,\quad
\Delta_r^0=r^2+a^2,\quad \Delta_y^0=a^2-y^2.
\]
Their Kerr–Schild metric is
\[
ds^2=d\bar s^2+\Phi(r,y)l\otimes l,\quad
l=-dt+\epsilon\frac{\Sigma}{\Delta_r^0}dr-\frac{\Delta_y^0}{a}d\phi.
\]
Appendix A gives
\[
g_{t\phi}=\frac{\Phi\Delta_y^0}{a},\quad
g_{\phi\phi}=\frac{\Delta_y^0}{a^2}(\Delta_y^0\Phi+\Delta_r^0).
\]
Thus the stationary zero-angular-momentum angular shift, in the FPS phi orientation, is exactly
\[
\boxed{\omega_{\rm FPS}=-\frac{g_{t\phi}}{g_{\phi\phi}}
=-\frac{a\Phi}{\Delta_y^0\Phi+\Delta_r^0}.}
\]
It is derived from the published metric, not introduced as a free profile.

## 2. Local Kerr limit

As ell tends to zero, \(\Phi\to\Phi_0=2Mr/(r^2+y^2)\). Therefore
\[
\omega_{\rm FPS}^{(0)}
=-\frac{2Mar}{(r^2+a^2)(r^2+y^2)+2Mr(a^2-y^2)}
=-\frac{2Mar}{A},
\]
where
\[
A=(r^2+a^2)^2-a^2(r^2-2Mr+a^2)\sin^2\theta.
\]
The minus sign is the azimuthal-orientation convention in the FPS coordinates; reversing phi gives the familiar positive Boyer–Lindquist ZAMO angular velocity. The exact symbolic residual is zero.

For GF1 the actual potential is
\[
\Phi=\mu\,\Re\left(\frac{\operatorname{erf}\zeta}{\zeta}\right),\quad
\mu=M/\ell,\quad
\zeta=\begin{cases}(r+iy)/(2\ell),&r>|y|,\\(y+ir)/(2\ell),&r<|y|.\end{cases}
\]
It is continuous at r=|y|. Substitution in the boxed expression incorporates the FPS nonlocality. The authors note that the resulting metric is generally noncircular.

## 3. Kerr–Schild orthonormal tetrad

A principal Carter tetrad assumes circular structure that is generally lost in the FPS nonlocal metric. We therefore do not call the following a Carter tetrad. Use the flat oblate coframe
\[
\bar e^0=dt,\quad \bar e^1=\sqrt{\Sigma/\Delta_r^0}\,dr,\quad
\bar e^2=\sqrt{\Sigma/\Delta_y^0}\,dy,\quad
\bar e^3=\frac{\sqrt{\Delta_r^0\Delta_y^0}}{a}\,d\phi,
\]
with \(\eta=\mathrm{diag}(-1,1,1,1)\). If l_a are the null one-form components in this background coframe and l^a=eta^{ab}l_b, then
\[
e^a=\bar e^a+\frac{\Phi}{2}l^a l
\]
satisfies exactly \(g=\eta_{ab}e^a\otimes e^b=\bar g+\Phi l\otimes l\).
The symbolic audit verifies the full metric identity.

## 4. Opposite-spin cap gluing

Take \(a_-=-a_+\) and
\[
(t_-,r_-,y_-,\phi_-)=(t_+,r_+,y_+,-\phi_+).
\]
Since \(y=a\cos\theta\), theta reflection \(\theta_- =\pi-\theta_+\) gives y_-=y_+. Thus Sigma, both Delta functions, and Phi(r,y) agree on the caps. With J=diag(1,1,1,-1),
\[
\boxed{J^Tg(a_-,y)J=g(a_+,y).}
\]
The Kerr–Schild coframe pulls back exactly: the sign change in 1/a is cancelled by dphi_-=-dphi_+. The null one-form is invariant. This is stronger than matching only the induced two-metric on a throat section.

## 5. Octant signs and the mixed 49 sector

At fixed (r,y), the global axial shift has one sign fixed by a and the chosen orientation. Its local Cartesian velocity components reverse across octants:
\[
\mathbf v_s\propto(-s_y,s_x,0),\quad s_i\in\{-1,+1\}.
\]
The signed kernel \(C_{st}=(s_xt_x+s_yt_y)/3\) has 16 negative, 16 positive, 32 zero entries; all row and column sums vanish, so it lies in \(V_7\otimes V_7\), dimension 49. Its rank is 2. Membership in this 49-dimensional representation space does not prove 49 independent dynamical modes.

The next stage is to evaluate omega_FPS across a specified domain and construct the weighted octant operator. A physical spectrum requires a field-equation-derived operator, inner product, and boundary conditions.

## 6. Reproduction and scope

Run python scripts/audit_fps_kerr_cap_tetrad.py and python -m unittest tests.test_fps_kerr_cap_tetrad -v. The script uses SymPy and writes research/data/FPS_KERR_CAP_TETRAD_2026-12-13.json.

This is an exact algebraic audit of the published FPS Kerr–Schild ansatz and opposite-spin pullback. It is not a solution of the full infinite-derivative equations, does not construct a smooth PSU throat, and does not infer a stress tensor or NEC from kinematic gluing.

## Reference

V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” Symmetry 15 (2023), 1771, DOI 10.3390/sym15091771, arXiv:2308.00114; especially Eqs. (13), (15)–(16), (72)–(77), Appendix A (A1)–(A2).


## 7. GF1 numerical weighting on the exterior

A reproducible benchmark was evaluated with M=1, a/M=0.7, ell/M=1/3 (mu=3), using the actual exterior GF1 potential Phi=mu Re[erf((r+i y)/(2 ell))/((r+i y)/(2 ell))]. At an octant representative y= a s_z/sqrt(3), the potential and the denominator of omega are even in y. Therefore the scalar FPS shift is the same in all eight octants; the signed local velocity directions still differ.

| r/M | omega_FPS M | nonzero singular value of weighted 8x8 kernel |
|---:|---:|---:|
| 1.714143 (Kerr horizon reference) | -0.204251751 | 0.111250074 |
| 2 | -0.140002446 | 0.052268493 |
| 3 | -0.0472334506 | 0.00594933027 |
| 5 | -0.0108580996 | 0.000314395537 |

For K_st=omega_s omega_t (s_x t_x+s_y t_y)/3, all eight weights coincide at these symmetric octant representatives. The weighted kernel is therefore omega^2 C: it retains 16 negative, 16 positive, 32 zero entries, zero row/column sums, and rank 2. Its two nonzero singular values are both 8 omega^2/3. This explicitly shows the FPS radial attenuation but does not produce 49 independent modes.

Reproduce with scripts/audit_fps_kerr_octant_weighting.py and tests.test_fps_kerr_octant_weighting. The benchmark is a numerical evaluation of the FPS metric ansatz, not a solution of its full nonlocal field equations.
