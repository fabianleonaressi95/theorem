# PSU–Anti-Twin: anisotropic \(T^3\) tetrad extension

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the connection, torsion, and flatness identities of the explicitly stated diagonal coframe; `CONDITIONAL` for interpreting the three PSU profiles \(A_i\) as logarithmic radial expansion rates; `OPEN` for identifying this product-torus ansatz with the actual embedded PSU toroidal geometry and for deriving its field equations.

This is the next geometric layer after `PSU_FROLOV_WEITZENBOECK_RADIAL_SECTOR.md`. It extends the radial-time block to three independent periodic spatial directions without claiming that the source geometry has already fixed these scale factors.

## 1. An explicit global spatial chart

Take \(x^i\sim x^i+L_i\), \(i=1,2,3\), as periodic coordinates on a three-torus. On the two-ended radial domain \(l\in\mathbb R\), use
\[
 ds^2=-N(l)^2dt^2+dl^2+
 H_1(l)^2(dx^1)^2+H_2(l)^2(dx^2)^2+H_3(l)^2(dx^3)^2,
\]
with \(N,H_i>0\). The global coframe is
\[
 e^0=N(l)dt,\quad e^1=dl,\quad
 e^2=H_1(l)dx^1,\quad e^3=H_2(l)dx^2,\quad e^4=H_3(l)dx^3.
\]
Here \(e^0,\ldots,e^4\) are five coframe legs: time, radial, and three independent periodic spatial directions. This is a \(4+1\)-dimensional product-torus model. If the intended PSU spacetime is \(3+1\)-dimensional with a two-torus spatial section, one of these three periodic directions must instead be identified as an internal/configuration coordinate and removed from the spacetime tetrad. We do not silently make that identification.

The coframe is globally defined on the product chart. In this chosen global frame set the inertial spin connection to zero. The resulting Weitzenböck connection is flat by construction; its torsion is generally nonzero. A local Lorentz change of frame must transform the inertial spin connection with the tetrad.

## 2. Exact Weitzenböck connection and torsion

Use
\[
 \Gamma^\rho{}_{\nu\mu}
 =e_a{}^\rho(\partial_\mu e^a{}_\nu+
 \omega^a{}_{b\mu}e^b{}_\nu),\qquad
 T^\rho{}_{\mu\nu}
 =\Gamma^\rho{}_{\nu\mu}-\Gamma^\rho{}_{\mu\nu},
\]
with \(\omega^a{}_{b\mu}=0\) in the displayed global frame. The only nonzero connection coefficients are
\[
 \Gamma^t{}_{tl}=\frac{N'}N,\qquad
 \Gamma^{x^i}{}_{x^i l}=\frac{H_i'}{H_i}\quad(i=1,2,3).
\]
The independent torsion components are
\[
 T^t{}_{lt}=\frac{N'}N,\qquad
 T^{x^i}{}_{l x^i}=\frac{H_i'}{H_i},
\]
together with their antisymmetric partners
\(T^t{}_{tl}=-N'/N\) and
\(T^{x^i}{}_{x^i l}=-H_i'/H_i\).
All Weitzenböck curvature components vanish exactly. The script
`scripts/audit_psu_anisotropic_t3_tetrad.py` constructs all connection, torsion, and curvature components rather than checking only selected entries.

## 3. Conditional geometric promotion of the PSU triplet

The preserved PSU profiles are
\[
 A_1=\frac1r,\qquad A_2=\frac1{R+r},\qquad
 A_3=\frac{R}{r(R+r)},\qquad A_1=A_2+A_3.
\]
They have dimensions of inverse length. They are not scale factors. A geometrically meaningful *conditional identification* is to regard them as radial logarithmic rates:
\[
 \boxed{\frac{d}{dl}\log H_i(l)=A_i(l).}
\]
If this identification is independently justified by the PSU geometry, integration gives
\[
 H_i(l)=H_i(l_0)\exp\left(\int_{l_0}^{l}A_i(s)\,ds\right).
\]
The exact triplet identity then implies
\[
 \frac{d}{dl}\log\frac{H_1}{H_2H_3}=0,
 \qquad
 \boxed{H_1(l)=C\,H_2(l)H_3(l)}
\]
for a constant \(C>0\) (with coordinate units absorbed into \(C\)). This is the first explicit metric-level consequence of the triplet law, conditional on the logarithmic-rate map.

At \(R/r=1/2\), the rates are \(A_1:A_2:A_3=3:2:1\). If the ratio is constant along \(l\), then for a parameter \(s(l)\) satisfying \(ds/dl=A_3(l)\),
\[
 H_1\propto e^{3s},\qquad H_2\propto e^{2s},\qquad
 H_3\propto e^{s}.
\]
This is an exact integration of the conditional rate ansatz, not evidence that the physical PSU metric has these scale factors.

## 4. Throat regularity conditions

For a reflection-symmetric two-ended background, a sufficient smooth even-profile condition is
\[
 N(-l)=N(l),\qquad H_i(-l)=H_i(l),\qquad
 N(0)>0,\quad H_i(0)>0,\quad H_i'(0)=0.
\]
These conditions give a regular non-horizon throat in this static ansatz. They do not determine \(H_i''(0)\), the stress tensor, or the dynamical matching. If the conditional identification \(H_i'/H_i=A_i\) is used, evenness requires each \(A_i\) to be odd in \(l\); the positive constant-radius expressions \(1/r,1/(R+r),R/[r(R+r)]\) do not satisfy that by themselves. A signed radial profile or a different matching prescription is therefore required. This parity condition is an important consistency gate, not a detail to hide.

## 5. Dimensional gate: \(4+1\) product model versus \(3+1\) PSU spacetime

The displayed coframe has five legs and therefore describes a \(4+1\)-dimensional metric. It is the minimal direct realization of three independent periodic scale directions plus the radial throat and time. It must not be presented as a \(3+1\)-dimensional physical tetrad.

There are two mathematically distinct continuations:
1. **Internal-mode interpretation:** retain \(H_3dx^3\) as an internal/configuration-space direction, not a spacetime leg, and derive the reduced \(3+1\)-dimensional action.
2. **Two-torus spacetime interpretation:** use only \(H_1dx^1,H_2dx^2\) as periodic spatial legs and treat \(A_3\) as a derived anisotropy/rate, not as a third independent spatial coframe leg.

Choosing between them requires the source model to specify what the third PSU direction represents. This PR does not choose on the user's behalf.

## 6. Green operator and reduced dynamics remain downstream

The lapse and tetrad do not by themselves determine the Frolov Green kernel. One must still specify the spatial operator \(\mathcal L_\Sigma\), invariant measure, domain, and boundary conditions at both ends and at the throat. Only then can one calculate
\[
 M_{AB}=G\iint\psi_A(x)G_\Sigma(x,y)\psi_B(y)\,d\mu(x)d\mu(y).
\]
The \(64=1+7+7+49\) mode bookkeeping is preserved, but no numerical \(M_{AB}\), self-energy, Hamiltonian, or six physical involutions are asserted.

## 7. Status

| Statement | Status |
|---|---|
| Connection/torsion/zero-curvature identities for the displayed \(4+1\) coframe | `EXACT_CERTIFICATE` |
| \(A_1=A_2+A_3\) and \(H_1=C H_2H_3\) under \(H_i'/H_i=A_i\) | `EXACT_CERTIFICATE` algebraically; `CONDITIONAL` physical interpretation |
| Smooth even throat conditions | `CONDITIONAL` sufficient conditions on the ansatz |
| Identification of \(A_i\) with physical logarithmic rates | `OPEN` |
| Choice between internal third mode and two-torus \(3+1\) spacetime | `OPEN` |
| Full PSU field equations, Green matrix, and Q6 transitions | `OPEN` |

Run `python scripts/audit_psu_anisotropic_t3_tetrad.py` and `python -m unittest tests.test_psu_anisotropic_t3_tetrad`.
