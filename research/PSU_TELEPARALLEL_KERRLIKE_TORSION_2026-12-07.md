# PSU–Anti-Twin: covariant Weitzenböck connection and torsion on the Kerr-like throat

**Date:** 7 December 2026  
**Base geometry:** merged Kerr-like oblate two-ended metric (PR #1089).  
**Status:** exact local teleparallel construction on each exterior patch; exact torsion and contorsion formulas for the stated reference connection; numerical parity/regularity audit. A single globally smooth inertial tetrad across the throat and a matter-derived PSU spin current remain open.

## 1. Why the Levi-Civita calculation is not the final calculation

The preceding radial spin-connection note computes the torsion-free Levi-Civita connection. Here the coframe is retained but the Lorentz connection is chosen independently. The covariant teleparallel pair is
\[
(e^a,\omega^a{}_b),\qquad R^a{}_b(\omega)=0,\qquad
T^a=de^a+\omega^a{}_b\wedge e^b.
\]
The inertial spin connection is not set to zero in the oblate coordinate tetrad. It is fixed by a flat reference tetrad, so coordinate/rotation inertia is not mistaken for gravitational torsion.

We work in \(G=c=1\), signature \((-+++)\), \(\chi=\cos\theta\), and on each end use the outward proper coordinate \(x=|\ell|\ge0\), with sheet label \(s=+1\) (PSU) or \(s=-1\) (Anti-Twin).

## 2. Metric and physical coframe

Define
\[
K=x^2+r_0^2,\quad r^2=x^2+r_0^2-a^2=K-a^2,
\]
\[
\Sigma=r^2+a^2\chi^2=x^2+r_0^2-a^2(1-\chi^2),
\quad C=\sqrt{(1-\chi^2)K}.
\]
The regular parameter range is \(r_0>|a|\). The coframe on either outward patch is
\[
\boxed{
e^0=dt,\quad e^1=\frac{\sqrt\Sigma}{r}dx,\quad
e^2=\frac{\sqrt\Sigma}{\sqrt{1-\chi^2}}d\chi,\quad
e^3=C[d\varphi-\Omega_s(x)dt].
}
\]
It reproduces the Kerr-like two-ended metric. Here \(\Omega_+(x)=\Omega(x)\) and \(\Omega_-(x)=\Omega(-x)\), where the signed profile obeys
\[
\Omega'(\ell)=-\frac{6J_{\rm ADM}}
{(\ell^2+r_0^2)^{3/2}\sqrt{\ell^2+r_0^2-a^2}},
\quad \Omega(+\infty)=0.
\]
Writing
\[
\Omega_-=2\Omega(0),
\]
evenness of \(\Omega'(\ell)\) gives the exact identity
\[
\Omega(-x)=\Omega_- -\Omega(x).
\]

## 3. Inertial spin connection: flat oblate reference tetrad

The flat reference spatial metric is Euclidean space in oblate spheroidal coordinates:
\[
d\bar s^2=-dt^2+
\frac{\Sigma}{K}dr^2+
\frac{\Sigma}{1-\chi^2}d\chi^2+
(1-\chi^2)K(d\varphi-\Omega_{\rm ref,s}dt)^2,
\]
where \(r^2=K-a^2\), \(dr/dx=x/r\), and \(\Omega_{\rm ref,s}\) is constant on each end. It is flat because the spatial part is the Euclidean metric under
\[
X=\sqrt K\sqrt{1-\chi^2}\cos\varphi,\quad
Y=\sqrt K\sqrt{1-\chi^2}\sin\varphi,\quad
Z=r\chi,
\]
and the constant angular shift is removed by \(\bar\varphi=\varphi-\Omega_{\rm ref,s}t\).

Choose the asymptotically nonrotating frame separately on each end:
\[
\Omega_{\rm ref,+}=0,\qquad \Omega_{\rm ref,-}=\Omega_-.
\]
The reference coframe is
\[
\bar e^0=e^0,\quad
\bar e^1=\frac{x}{\sqrt K}e^1,\quad
\bar e^2=e^2,\quad
\bar e^3=e^3+C\delta\Omega_s e^0,
\]
where
\[
\delta\Omega_s=\Omega_s-\Omega_{\rm ref,s}=s\,\Omega(x).
\]
The last equality follows from the two-ended normalization above.

The Levi-Civita connection of this *flat reference metric* is the inertial Weitzenböck spin connection. In terms of the reference coframe:
\[
\boxed{
\begin{aligned}
\omega^1{}_2&=
\frac{a^2\chi\sqrt{1-\chi^2}}{\Sigma^{3/2}}\bar e^1
-\frac{r\sqrt K}{\Sigma^{3/2}}\bar e^2,\\
\omega^1{}_3&=-\frac{r}{\sqrt K\sqrt\Sigma}\bar e^3,\\
\omega^2{}_3&=\frac{\chi}{\sqrt{1-\chi^2}\sqrt\Sigma}\bar e^3,
\end{aligned}}
\]
with \(\omega^0{}_a=0\) and \(\omega_{ab}=-\omega_{ba}\). These are the standard oblate-spheroidal inertial terms; they are not zero in this coordinate tetrad. Since this connection is the pullback of the Levi-Civita connection of the explicitly flat reference metric,
\[
\boxed{R^a{}_b(\omega)=0}
\]
on each regular exterior patch (with the usual overlapping angular charts at the axis).

**Throat caveat:** the oblate reference radial coordinate has \(dr/dx=0\) at \(x=0\). The connection one-forms have finite one-sided limits, but this reference tetrad is not a nondegenerate global reference coframe at the throat itself. The construction is therefore patchwise on the two exteriors. A global flat spin bundle with an explicit PSU/Anti-Twin transition function is a separate open problem; we do not claim a globally smooth Weitzenböck gauge from this local reference alone.

## 4. Torsion in the outward orthonormal frame

Put \(s_\theta=\sqrt{1-\chi^2}\), and define
\[
\begin{aligned}
P&=\frac{a^2\chi s_\theta}{\Sigma^{3/2}},&
Q&=-\frac{r\sqrt K}{\Sigma^{3/2}},\\
U&=-\frac{r}{\sqrt K\sqrt\Sigma},&
V&=\frac{\chi}{s_\theta\sqrt\Sigma},\\
\Omega_{s,x}&=s\,\Omega'(x).
\end{aligned}
\]
Then the nonzero torsion two-forms are
\[
\boxed{
\begin{aligned}
T^1={}&P\left(\frac{x}{\sqrt K}-1\right)e^1\wedge e^2
+U C\,\delta\Omega_s\,e^0\wedge e^3,\\
T^2={}&\frac{r(x-\sqrt K)}{\Sigma^{3/2}}e^1\wedge e^2
+V C\,\delta\Omega_s\,e^0\wedge e^3,\\
T^3={}&\frac{r}{\sqrt{K\Sigma}}
\left(\frac{x}{\sqrt K}-1\right)e^1\wedge e^3\\
&+C\frac{r}{\sqrt\Sigma}
\left(\Omega_{s,x}+\frac{\delta\Omega_s}{\sqrt K}\right)e^0\wedge e^1
-V C\,\delta\Omega_s\,e^0\wedge e^2.
\end{aligned}}
\]
All omitted components vanish in this frame. These expressions follow directly from \(de^a+\omega^a{}_b\wedge e^b\); no field equation or matter source has been inserted.

The torsion has two structurally different parts:
- **even geometric part:** the terms proportional to \(a^2\), \(x-\sqrt K\), and \(x/\sqrt K-1\);
- **rotational part:** the terms proportional to \(\delta\Omega_s\) and \(\Omega_{s,x}\).

At the throat \(x=0\), every coefficient is finite for \(r_0>|a|\) and \(|\chi|<1\). The apparent \(\sin\theta\) denominators are chart effects of the azimuthal frame; use overlapping regular angular tetrads at the axis before assigning physical meaning to a polar limit.

## 5. Exact PSU/Anti-Twin sign map

From the exact two-ended identity,
\[
\delta\Omega_-(x)=-\delta\Omega_+(x),\qquad
\Omega_{-,x}(x)=-\Omega_{+,x}(x).
\]
Therefore, under identification of the two *outward* orthonormal frames:
\[
\boxed{T_{\rm even}^{(-)}=T_{\rm even}^{(+)},\qquad
T_{\rm rot}^{(-)}=-T_{\rm rot}^{(+)}.}
\]
This is the desired constructed tetrad-to-torsion relative-rotation sign map. It is not imposed by hand. It follows from the signed Kerr-like profile and the separate asymptotic nonrotating frames.

Define the relative torsion after outward-frame identification by
\[
T_{\rm rel}=\frac12(T_+-\mathcal I^*T_-).
\]
Then its rotational part equals the PSU rotational torsion, while the common even geometric part cancels. The map \(\mathcal I\) here identifies local outward frames; a global orientation-reversing gluing requires its own Pin/Spin-bundle transition and is not silently assumed.

## 6. Contorsion

Use the convention
\[
\Gamma(W)=\Gamma(LC)+K,\qquad
\omega(W)=\mathring\omega+K.
\]
In frame components, lower the first torsion index with \(\eta=\mathrm{diag}(-1,1,1,1)\). The contorsion is determined algebraically by
\[
\boxed{
K_{ab c}=\frac12\left(
-T_{ab c}-T_{bc a}+T_{ca b}
\right),\qquad K_{ab c}=-K_{ba c}.
}
\]
It satisfies
\[
T_{a b c}=K_{a c b}-K_{a b c}.
\]
The audit constructs all 64 torsion components, computes all 64 contorsion components, and checks antisymmetry and exact reconstruction. Hence the Levi-Civita spin connection can be recovered as
\[
\mathring\omega^{ab}=\omega^{ab}(W)-K^{ab}.
\]
This relation makes precise how the preceding Levi-Civita calculation and the present teleparallel calculation describe the same tetrad with different connections.

For spinors, with the convention (Dpsi=dpsi+\frac14\omega_{ab}\gamma^{ab}\psi),
[
D^{(W)}=d+\frac14\omega_{ab}(W)\gamma^{ab},qquad
D^{(LC)}=D^{(W)}-\frac14K_{ab}\gamma^{ab}.
]
Because (R(\omega(W))=0), the Weitzenböck spin connection is locally inertial/pure gauge on each simply connected exterior patch. The nontrivial comparison with the Levi-Civita spin transport is carried by the contorsion term. Thus a nonzero torsion tensor does not, by itself, prove an independent fermionic spin current or a PSU transfer current; that requires a specified fermion action and its variation with respect to the independent connection.

## 7. What this does and does not establish

**Established for this chosen teleparallel reference:**
- an explicit flat inertial spin connection on each exterior patch;
- \(R^a{}_b(\omega)=0\) by construction from the flat oblate reference metric;
- explicit torsion and contorsion;
- finite one-sided torsion coefficients at the throat;
- exact even/odd decomposition under PSU/Anti-Twin outward-frame identification.

**Not established:**
- a single nondegenerate global reference tetrad through the throat;
- a PSU microscopic matter action or independent spin current;
- that torsion itself is a charge/information-transfer current;
- polar localization of transfer;
- a continuum-to-Q6 projection or a selection rule in the \(1+7+7+49\) sectors.

The next physical derivation must add a gauge current and its interface coupling independently of the Lorentz spin connection. The Q6 projection must then preserve the 49 mixed modes rather than treating the state space as an undifferentiated 64-cube.
