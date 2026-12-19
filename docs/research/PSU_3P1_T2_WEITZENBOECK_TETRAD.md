# PSU–Anti-Twin: a \(3+1\)-dimensional two-torus tetrad from the radial pullback

Date: 2026-12-10

**Status:** EXACT_CERTIFICATE for the stated coframe, Weitzenböck connection/torsion/flatness, and pulled-back triplet identity; CONDITIONAL for interpreting \(r(l)=\sqrt{r_0^2+l^2}\) as the physical PSU throat coordinate; OPEN for deriving \(N(l)\), the source action, stress tensor, and Frolov Green operator.

## 1. Proper-distance radial profile

Let \(l\in\mathbb R\) be proper radial distance and choose
\[
r(l)=\sqrt{r_0^2+l^2},\qquad r_0>0,\quad R>0.
\]
Then \(r\) is even and \(r'=l/r\) is odd. Pull back the PSU profiles
\[
A_1(r)=1/r,\quad A_2(r)=1/(R+r),\quad A_3(r)=R/[r(R+r)]
\]
to proper distance:
\[
a_i(l)=r'(l)A_i(r(l)).
\]
Thus
\[
a_1=r'/r,\quad a_2=r'/(R+r),\quad
a_3=Rr'/[r(R+r)],\quad \boxed{a_1=a_2+a_3}.
\]
All three are smooth, odd, and vanish at \(l=0\). This fixes the parity defect of treating the positive \(A_i(r)\) themselves as proper-distance derivatives.

## 2. Physical \(3+1\) coframe

Take periodic coordinates \(x\sim x+L_x\), \(y\sim y+L_y\) on \(T^2\), and set
\[
H_1(l)=c_1r(l),\qquad H_2(l)=c_2(R+r(l)),\quad c_1,c_2>0.
\]
Then
\[
ds^2=-N(l)^2dt^2+dl^2+H_1(l)^2dx^2+H_2(l)^2dy^2,
\]
\[
e^0=Ndt,\quad e^1=dl,\quad e^2=H_1dx,\quad e^3=H_2dy.
\]
There are exactly four legs: time, radial, and two toroidal spatial directions.

Their logarithmic rates are
\[
H_1'/H_1=a_1,\qquad H_2'/H_2=a_2,\qquad
(\log(H_1/H_2))'=a_1-a_2=a_3.
\]
Hence all three PSU profiles have a role: \(a_1,a_2\) are the two cycle expansion rates and \(a_3\) is their relative anisotropic expansion. In particular
\[
H_1/H_2=(c_1/c_2)\,r/(R+r).
\]

## 3. Exact Weitzenböck connection and torsion

In this displayed global coframe choose inertial spin connection \(\omega^a{}_{b\mu}=0\). With
\[
\Gamma^\rho{}_{\nu\mu}
=e_a{}^\rho(\partial_\mu e^a{}_\nu+\omega^a{}_{b\mu}e^b{}_\nu),\quad
T^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\nu\mu}-\Gamma^\rho{}_{\mu\nu},
\]
the only nonzero connection coefficients are
\[
\Gamma^t{}_{tl}=N'/N,\quad \Gamma^x{}_{xl}=a_1,\quad
\Gamma^y{}_{yl}=a_2.
\]
Independent torsion components:
\[
T^t{}_{lt}=N'/N,\quad T^x{}_{lx}=a_1,\quad T^y{}_{ly}=a_2,
\]
plus their antisymmetric partners with opposite sign. The full Weitzenböck curvature vanishes identically. Under a local Lorentz transformation, the inertial spin connection must transform together with the coframe.

## 4. Throat regularity

For smooth positive even \(N(l)\), the metric is smooth and reflection symmetric:
\[
N(-l)=N(l),\quad H_i(-l)=H_i(l),\quad
N(0)>0,\ H_i(0)>0,\ H_i'(0)=0.
\]
The throat is non-horizon in this static ansatz if \(N(0)>0\). This kinematic regularity does not prove that the field equations support the throat; the source stress tensor and dynamical equations remain to be derived.

## 5. Frolov Green operator

The two-ended lapse matching condition remains
\[
\alpha_+^0\sqrt{1-2\varphi_+}
=\alpha_-^0\sqrt{1-2\varphi_-}.
\]
It constrains the induced time metric but does not determine \(N(l)\) or a Green kernel.

For the \(T^2\) spatial section the measure is
\[
d\mu_\Sigma=H_1H_2\,dl\,dx\,dy.
\]
A concrete candidate scalar operator is
\[
\Delta_\Sigma f=
\frac1{H_1H_2}\partial_l(H_1H_2\partial_lf)
+\frac1{H_1^2}\partial_x^2f+\frac1{H_2^2}\partial_y^2f,
\quad \mathcal L_\Sigma=-\Delta_\Sigma+\mu^2,\ \mu>0.
\]
Its Green kernel solves
\[
\mathcal L_{\Sigma,x}G_\Sigma(x,y)
=\delta_\Sigma(x,y)/(H_1H_2).
\]
The domain and boundary conditions at both asymptotic ends, plus any throat matching condition, must still be fixed. Until then the Green kernel and its 64-mode projection are a boundary-value problem, not an evaluated matrix. Preserve the target decomposition \(64=1+7+7+49\); a normalized basis and its map to torus modes are still needed.

## 6. Status

| Claim | Status |
|---|---|
| Four-dimensional \(T^2\) coframe and connection/torsion/flatness | EXACT_CERTIFICATE for this coframe |
| Pulled-back rates and \(a_1=a_2+a_3\) | EXACT_CERTIFICATE |
| Physical interpretation of \(r(l),N(l),c_i\) | CONDITIONAL |
| Teleparallel/matter field equations and throat support | OPEN |
| Frolov Green boundary-value problem and numerical \(M_{AB}\) | OPEN |
| Effective Hamiltonian and physical Q6 involutions | OPEN |

Reproducible commands: python scripts/audit_psu_3p1_t2_tetrad.py and python -m unittest tests.test_psu_3p1_t2_tetrad.
