# PSU–Anti-Twin: explicit coframe, radial spin connection and throat matching

**Date:** 7 December 2026  
**Geometric seed:** merged Kerr-like oblate two-ended metric, PR #1089.  
**Status:** exact tetrad/connection calculation for the stated metric and torsion-free Levi-Civita connection. Spin transport is computed along a specified radial path. It is not yet a PSU matter-derived connection or a polar charge-transfer law.

## 1. Input metric

Use the signed proper coordinate \(\ell\), \(\chi=\cos\theta\), signature \((-+++)\), and \(G=c=1\). The merged Kerr-like geometry is
\[
ds^2=-dt^2+A^2d\ell^2+B^2d\chi^2+
C^2(d\varphi-\Omega(\ell)dt)^2,
\]
where
\[
R^2(\ell)=\ell^2+r_0^2-a^2,\quad
\Sigma(\ell,\chi)=\ell^2+r_0^2-a^2(1-\chi^2),
\]
\[
A^2=\frac{\Sigma}{R^2},\qquad
B^2=\frac{\Sigma}{1-\chi^2},\qquad
C^2=(1-\chi^2)(\ell^2+r_0^2),
\]
and
\[
\Omega'(\ell)=
-\frac{6J_{\rm ADM}}
{(\ell^2+r_0^2)^{3/2}\sqrt{\ell^2+r_0^2-a^2}},
\qquad |a|<r_0.
\]
This is the Kerr-like/Teo wormhole with reconstructed anisotropic effective source, not vacuum Kerr.

## 2. Orthonormal coframe and dual frame

A regular orthonormal coframe away from the usual polar-coordinate chart singularities is
\[
\boxed{
e^0=dt,\quad e^1=A\,d\ell,\quad
e^2=B\,d\chi,\quad
e^3=C(d\varphi-\Omega dt).
}
\]
It gives \(g=-(e^0)^2+(e^1)^2+(e^2)^2+(e^3)^2\). The dual frame is
\[
E_0=\partial_t+\Omega\partial_\varphi,\quad
E_1=A^{-1}\partial_\ell,\quad
E_2=B^{-1}\partial_\chi,\quad
E_3=C^{-1}\partial_\varphi.
\]
In particular \(E_0\) is the unit normal/ZAMO congruence for this unit-lapse metric. It is an observer frame, not an intrinsic-spin degree of freedom.

## 3. Cartan calculation

The torsion-free connection is fixed by
\[
de^a+\omega^a{}_b\wedge e^b=0,\qquad
\omega_{ab}=-\omega_{ba}.
\]
For radial transport at fixed \((t,\chi,\varphi)\), only two independent lower-index connection components are nonzero:
\[
\boxed{
\omega_{03}(E_1)=
\frac{3J_{\rm ADM}\sqrt{1-\chi^2}\sqrt{R^2}}
{(\ell^2+r_0^2)\Sigma},
}
\]
\[
\boxed{
\omega_{12}(E_1)=
\frac{a^2\chi\sqrt{1-\chi^2}}{\Sigma^{3/2}}.
}
\]
Since \(d\ell(E_1)=1/A\), the coordinate-path coefficients are
\[
\boxed{
\omega_{03,\ell}=
\frac{3J_{\rm ADM}R^2\sqrt{1-\chi^2}}
{(\ell^2+r_0^2)\Sigma^{3/2}},
\qquad
\omega_{12,\ell}=
\frac{a^2\chi\sqrt{R^2(1-\chi^2)}}{\Sigma^2}.
}
\]
All other \(\omega_{ab,\ell}\) vanish in this coframe along this radial path. The result follows from the coframe structure equations; it is not obtained by identifying the ZAMO angular velocity with spin.

Both coefficients are finite at \(\ell=0\) for \(|a|<r_0\) and \(|\chi|<1\). Their parity in \(\ell\) is even. Thus the same global coframe has no jump in the radial connection at the throat.

## 4. Throat matching

At \(\ell=0\),
\[
R^2(0)=r_0^2-a^2>0,\quad
\Sigma(0,\chi)=r_0^2-a^2(1-\chi^2)>0,
\]
\[
A(0,\chi)=\sqrt{\frac{r_0^2-a^2(1-\chi^2)}{r_0^2-a^2}},
\quad B(0,\chi)=\sqrt{\frac{r_0^2-a^2(1-\chi^2)}{1-\chi^2}},
\]
\[
C(0,\chi)=r_0\sqrt{1-\chi^2},\quad
e^3|_{\ell=0}=C(0,\chi)[d\varphi-\Omega(0)dt].
\]
These have the same limits from \(\ell<0\) and \(\ell>0\). There is no thin-shell delta term in the Levi-Civita connection from this matching: \(A,B,C,\Omega,\Omega'\) are continuous and finite at the throat in the admissible parameter range. This is a matching statement for the chosen global metric/coframe; independent PSU and Anti-Twin connections would require an additional junction condition.

The Kerr-like normalization from PR #1089 also gives
\[
\Omega(+\infty)=0,\qquad
\Omega(-\infty)=\Omega_-,\qquad
\boxed{\Omega(0)=\Omega_-/2.}
\]
The two asymptotic nonrotating frames differ by
\[
\varphi_-=\varphi-\Omega_-t.
\]
Its spin lift is the half-angle representation of this spatial frame rotation. With a fixed sign convention for the spin representation it is
\[
S_-(t)=\exp\!\left[-\frac12\Omega_-t\,\gamma^{12}\right].
\]
The sign reverses if the active/passive rotation convention is reversed. This is the clean geometric place where the spinorial half-angle enters; it does not turn the Schwarzschild radius factor \(2\) into \(\sqrt2\).

## 5. Radial spin transporter

Use
\[
D\psi=d\psi+\frac14\omega_{ab}\gamma^{ab}\psi,
\qquad \gamma^{ab}=\frac12[\gamma^a,\gamma^b].
\]
Along a radial path from \(-L\) to \(+L\),
\[
\mathcal W_{\rm spin}(L)=
\mathcal P\exp\left[
-\frac14\int_{-L}^{L}
\omega_{ab,\ell}\gamma^{ab}\,d\ell
\right].
\]
Only the \(03\) and \(12\) generators occur. They commute:
\[
[\gamma^{03},\gamma^{12}]=0.
\]
Consequently path ordering drops out for this particular radial path:
\[
\boxed{
\mathcal W_{\rm spin}(L)=
\exp\left[-\frac12
\left(I_{03}(L)\gamma^{03}+I_{12}(L)\gamma^{12}\right)\right],
}
\]
where
\[
I_{ab}(L)=\int_{-L}^{L}\omega_{ab,\ell}\,d\ell.
\]
The factor \(1/2\) in the last expression comes from summing both antisymmetric index orders in \(\omega_{ab}\gamma^{ab}\).

For the complete two-ended radial line, take \(L\to\infty\). The integrals converge. In the spherical limit \(a=0\),
\[
I_{12}=0,\qquad
\boxed{I_{03}(\infty)=\frac{6J_{\rm ADM}}{r_0^2}\sqrt{1-\chi^2}.}
\]
Thus at the equator the radial spin connection has a nonzero boost-sector integral, while it vanishes on the rotation axis in this coframe. For \(a\ne0\), an additional \(12\) rotation-sector contribution appears off the equator, proportional to \(a^2\chi\).

The open-path transporter is frame dependent in the expected gauge-covariant way: changing the endpoint tetrads conjugates it by their spin lifts. Its conjugacy class/appropriately matched endpoint map, not the raw matrix in an arbitrary tetrad, is the geometric comparison.

## 6. Consequence for the polar-exchange hypothesis

This calculation does **not** show a rotational spin-connection enhancement at the poles. In this coframe the dragging-induced radial coefficient \(\omega_{03,\ell}\) is proportional to \(\sin\theta\), so it vanishes on the axis and is largest toward the equator. The oblate term \(\omega_{12,\ell}\) is proportional to \(\chi\sin\theta\), and also vanishes at the coordinate axis; it is strongest away from both axis and equator for fixed \(\ell\).

The vanishing of the azimuthal coefficient on the axis is geometrically natural: the azimuthal orbit shrinks there. It does not rule out polar-localized gauge flux, topological charge, or boundary degrees of freedom. It does rule out claiming that this particular radial Levi-Civita spin transporter by itself predicts a pole-localized transfer current.

To establish polar charge exchange, one must add and derive a gauge/topological current and its interface coupling, then integrate it over regular polar caps. The spin connection and gauge connection are different bundles and must not be conflated.

## 7. Numerical benchmark and scope

The accompanying standard-library audit integrates \(I_{03},I_{12}\) on the compactified full radial line. It checks:
- finiteness and throat continuity for \(|a|<r_0\);
- evenness of the radial connection coefficients;
- vanishing \(I_{12}\) at \(a=0\);
- the analytic spherical result \(I_{03}=6J\sin\theta/r_0^2\);
- vanishing of the azimuthal radial coefficient on the axis;
- a reproducible oblate benchmark away from the axis.

This verifies the formulas for the stated metric. It does not compute an independent Einstein tensor, torsionful PSU connection, gauge-field flux, or Q6 selection rule.
