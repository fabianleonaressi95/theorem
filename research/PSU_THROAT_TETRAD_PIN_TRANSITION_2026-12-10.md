# PSU–Anti-Twin throat: tetrad transition, inertial-connection matching and Pin lift

**Date:** 10 December 2026  
**Status:** exact local seam map; explicit north/south angular-chart cocycle and single-valued Pin overlap lift; numerical regularity audit at both poles. A single global tetrad through the throat and the interface dynamics remain open.

## 1. Physical coframe transition

Use the signed global radial coordinate \(\ell\), and the two outward coordinates
\[
x_+=\ell,\qquad x_-=-\ell.
\]
The physical metric functions depend on \(x^2\), and the physical dragging profile is the same signed function \(\Omega(\ell)\) in both charts. The physical azimuthal coordinate is identified continuously, \(\varphi_-=\varphi_+\); the separate asymptotically nonrotating *reference* azimuths are discussed below.

At the throat, the outward orthonormal coframes obey
\[
e_-^0=e_+^0,\quad e_-^1=-e_+^1,\quad
e_-^2=e_+^2,\quad e_-^3=e_+^3.
\]
Thus the physical frame transition at a chosen seam base point is
\[
P=\operatorname{diag}(1,-1,1,1)\in O(1,3),\qquad \det P=-1,\quad P^2=I.
\]
It is a reversal of the outward normal, not an element of \(SO^+(1,3)\).

For signature \((-+++)\), the Pin representative is \(p=\gamma^1\) (up to sign). With the twisted adjoint action
\[
v\longmapsto -pvp^{-1},
\]
it reverses the spatial 1-axis and fixes the other three axes. Since \((\gamma^1)^2=+I\), this is a Pin\(^+\) lift with \(p^2=+I\). A Spin lift alone is not sufficient for this seam transition.

## 2. Why the old inertial connections do not match by \(P\) alone

The two exterior reference tetrads use different asymptotically nonrotating frames:
\[
\Omega_{\mathrm{ref},+}=0,\qquad
\Omega_{\mathrm{ref},-}=\Omega_-,
\qquad \Omega_-=2\Omega(0).
\]
At the throat, with \(C_0=r_0\sqrt{1-\chi^2}\),
\[
\bar e^3_+=C_0\,d\varphi,\qquad
\bar e^3_-=C_0(d\varphi-\Omega_-dt).
\]
The difference is not a Lorentz transformation between two coframes for one and the same reference metric: the two patchwise flat reference metrics have been normalized independently at their respective infinities. Consequently the constant physical reflection \(P\) is not, by itself, the required transition for the inertial spin connections.

Put
\[
r_*=\sqrt{r_0^2-a^2},\qquad
\Sigma_0=r_0^2-a^2(1-\chi^2),\qquad s_\theta=\sqrt{1-\chi^2}.
\]
The finite one-sided throat limits of the reference spin connection are
\[
\omega_{12}=Q\,\bar e^2,\quad
\omega_{13}=U\,\bar e^3,\quad
\omega_{23}=V\,\bar e^3,
\]
where
\[
Q=-\frac{r_0r_*}{\Sigma_0^{3/2}},\quad
U=-\frac{r_*}{r_0\sqrt{\Sigma_0}},\quad
V=\frac{\chi}{s_\theta\sqrt{\Sigma_0}},\quad
\bar e^2=\frac{\sqrt{\Sigma_0}}{s_\theta}d\chi.
\]
Define \(J_{ij}\) as the Lorentz-algebra matrix with entries \((J_{ij})^i{}_j=1\), \((J_{ij})^j{}_i=-1\). In the coordinate basis \((t,\chi,\varphi)\), the plus and minus pullbacks are
\[
A_\chi=qJ_{12},\quad A_\varphi=uJ_{13}+vJ_{23},\quad A_t=0,
\]
\[
B_\chi=qJ_{12},\quad B_\varphi=uJ_{13}+vJ_{23},\quad
B_t=-\Omega_-(uJ_{13}+vJ_{23}),
\]
with
\[
q=-\frac{r_0r_*}{\Sigma_0s_\theta},\qquad
u=-\frac{r_*s_\theta}{\sqrt{\Sigma_0}},\qquad
v=\frac{r_0\chi}{\sqrt{\Sigma_0}}.
\]
These are the one-sided limits in the outward physical frame convention. The audit computes the mismatch
\[
\mathcal R_\mu=B_\mu-P A_\mu P^{-1}.
\]
Generically \(\mathcal R_\mu\ne0\). This is not a curvature obstruction; it says that the seam map is not the constant matrix \(P\) away from the chosen base point.

## 3. Exact connection-matching equation and transition function

Let \(A=\iota^*\omega_+\) and \(B=\iota^*\omega_-\) be the pullbacks of the two flat inertial Lorentz connections to the throat \(\Sigma\). A valid frame transition \(\Lambda_\Sigma:\Sigma\to O(1,3)\), with base-point value
\[
\Lambda_\Sigma(p_0)=P,
\]
must obey the connection transformation law
\[
B=\Lambda_\Sigma A\Lambda_\Sigma^{-1}
+\Lambda_\Sigma d\Lambda_\Sigma^{-1}.
\]
Equivalently,
\[
\boxed{d\Lambda_\Sigma=\Lambda_\Sigma A-B\Lambda_\Sigma.}
\]
This equation is the actual seam-matching problem; it must not be replaced by \(P\) alone.

### Closed form on a regular throat chart

For the displayed one-sided connection, set
\[
A_\varphi(\chi)=u(\chi)J_{13}+v(\chi)J_{23},\qquad
q(\chi)=-\frac{r_0r_*}{\Sigma_0\sqrt{1-\chi^2}}.
\]
The flatness identities are
\[
u'(\chi)+q(\chi)v(\chi)=0,\qquad
v'(\chi)-q(\chi)u(\chi)=0,\qquad
u(\chi)^2+v(\chi)^2=1.
\]
Moreover,
\[
\int_0^\chi q(s)\,ds=-\alpha(\chi),\qquad
\alpha(\chi)=\arctan\!\frac{r_0\chi}{r_*\sqrt{1-\chi^2}}.
\]
Since \(J_{12}^3=-J_{12}\) and \(A_\varphi^3=-A_\varphi\), their exponentials have the Rodrigues form
\[
e^{\vartheta J}=I+\sin\vartheta\,J+
(1-\cos\vartheta)J^2.
\]
The common spatial parallel transport from the base point \((t,\chi,\varphi)=(0,0,0)\), along first \(\chi\) and then \(\varphi\), is
\[
U_\Sigma(\chi,\varphi)
=e^{-\varphi A_\varphi(\chi)}e^{\alpha(\chi)J_{12}}.
\]
The minus time component is \(B_t=-\Omega_-A_\varphi\), while \(A_t=0\). Therefore the full local seam transition is
\[
\boxed{
\Lambda_\Sigma(t,\chi,\varphi)=
e^{\Omega_-tA_\varphi(\chi)}
U_\Sigma(\chi,\varphi)\,
P\,U_\Sigma(\chi,\varphi)^{-1}.
}
\]
It equals \(P\) at the base point and solves
\[
\partial_\mu\Lambda_\Sigma
=\Lambda_\Sigma A_\mu-B_\mu\Lambda_\Sigma,
\qquad \mu\in\{t,\chi,\varphi\}.
\]
With \(\gamma^{ij}=\frac12[\gamma^i,\gamma^j]\), the corresponding local Pin lift in the same convention is
\[
\widetilde U_\Sigma
=\exp\!\left[-\frac{\varphi}{2}
(u\gamma^{13}+v\gamma^{23})\right]
\exp\!\left[\frac{\alpha}{2}\gamma^{12}\right],
\]
\[
\boxed{
\widetilde\Lambda_\Sigma
=\exp\!\left[\frac{\Omega_-t}{2}
(u\gamma^{13}+v\gamma^{23})\right]
\widetilde U_\Sigma\,\gamma^1\,
\widetilde U_\Sigma^{-1}.
}
\]
The two exponentials are the Spin lifts of the proper spatial transports; the single \(\gamma^1\) factor places the seam transition in the orientation-reversing Pin component.

### North/south angular charts and the overlap cocycle

Write \(\chi=\cos\theta\). The polar frame used above is singular at both poles, so use two regularizing frame gauges
\[
h_N(\varphi)=e^{\varphi J_{23}},\qquad
h_S(\varphi)=e^{-\varphi J_{23}}.
\]
For the parallel frame \(U_\Sigma\), define
\[
U_N=h_NU_\Sigma,\qquad U_S=h_SU_\Sigma.
\]
At the north pole,
\[
A_\varphi\longrightarrow J_{23},\qquad
\alpha\longrightarrow+\frac{\pi}{2},
\]
so
\[
U_N\longrightarrow e^{\frac{\pi}{2}J_{12}},
\]
independently of \(\varphi\). At the south pole,
\[
A_\varphi\longrightarrow-J_{23},\qquad
\alpha\longrightarrow-\frac{\pi}{2},
\]
and
\[
U_S\longrightarrow e^{-\frac{\pi}{2}J_{12}},
\]
also independently of \(\varphi\). The apparent polar-frame singularity is therefore removed in the corresponding regular chart.

On the annular overlap, the exact north-to-south transition is
\[
\boxed{
G_{NS}=h_Nh_S^{-1}=e^{2\varphi J_{23}}.
}
\]
It is single-valued:
\[
G_{NS}(0)=G_{NS}(2\pi)=I.
\]
The two local seam maps and their Pin lifts are
\[
\Lambda_N=h_N\Lambda_\Sigma h_N^{-1},\qquad
\Lambda_S=h_S\Lambda_\Sigma h_S^{-1},
\]
\[
\widetilde\Lambda_N=\widetilde h_N\widetilde\Lambda_\Sigma\widetilde h_N^{-1},\qquad
\widetilde\Lambda_S=\widetilde h_S\widetilde\Lambda_\Sigma\widetilde h_S^{-1}.
\]
and satisfy the exact overlap cocycle
\[
\boxed{\Lambda_N=G_{NS}\Lambda_SG_{NS}^{-1}.}
\]
The regularized connection is \(A^{N,S}=h_{N,S}Ah_{N,S}^{-1}-dh_{N,S}h_{N,S}^{-1}\). In local Cartesian polar coordinates \((x_N,y_N)=(\rho_N\cos\varphi,\rho_N\sin\varphi)\) and \((x_S,y_S)=(\rho_S\cos\varphi,\rho_S\sin\varphi)\), the audit checks that its coefficients have finite, azimuth-independent limits as \(\rho_N\to0\) and \(\rho_S\to0\).

### Spin and Pin monodromy

The local Spin lifts of the two regularizing gauges are
\[
\widetilde h_N=e^{\frac{\varphi}{2}\gamma^{23}},\qquad
\widetilde h_S=e^{-\frac{\varphi}{2}\gamma^{23}}.
\]
Each local gauge lift changes sign when \(\varphi\mapsto\varphi+2\pi\). The overlap lift, however, is
\[
\boxed{
\widetilde G_{NS}
=\widetilde h_N\widetilde h_S^{-1}
=e^{\varphi\gamma^{23}},
\qquad
\widetilde G_{NS}(2\pi)=+I.
}
\]
Thus the two local central signs cancel in the transition function. Since \(\gamma^1\) commutes with \(\gamma^{23}\), the Pin reflection lift is compatible with the overlap cocycle:
\[
[\widetilde G_{NS},\gamma^1]=0.
\]
This certifies the angular overlap and its \(2\pi\) monodromy. It does **not** prove the existence of one globally smooth tetrad through the two-sheet throat: the two-patch atlas is the global object, and the throat gluing remains orientation reversing.

The executable audit checks these equations by centered finite differences at a nontrivial benchmark point. This is a local closed form in the chosen angular chart; the global angular charts and their Spin/Pin monodromy are handled by the two-patch cocycle below.

For a path \(\gamma:p_0\to p\), let \(U_\pm(\gamma)\) be the parallel transports defined by
\[
dU_\pm=-\omega_\pm U_\pm,\qquad U_\pm(p_0)=I.
\]
Then the transition is
\[
\boxed{\Lambda_\Sigma(p)=U_-(\gamma)\,P\,U_+(\gamma)^{-1}.}
\]
Differentiation verifies the connection-matching equation exactly. Since both exterior inertial connections are flat, their pullbacks are flat. On a simply connected, consistently trivialized throat chart this construction is path independent. Global use still requires checking the angular-chart transition functions and the bundle trivialization; the formula does not silently erase those obligations.

The corresponding Pin transition is
\[
\boxed{\widetilde\Lambda_\Sigma(p)
=\widetilde U_-(\gamma)\,\gamma^1\,
\widetilde U_+(\gamma)^{-1},}
\]
where \(\widetilde U_\pm\) are the Spin lifts of the proper Lorentz parallel transports. This is Pin-valued because it contains one orientation-reversing factor. It is an atlas transition, so it need not square to the identity; the reverse transition is its inverse.

## 4. Executable audit and status

Run:
    python -m pytest -q tests/test_psu_throat_transition.py
    python audits/psu_throat_transition.py

The tests certify:
- the physical outward-frame transition \(P\), including determinant and square;
- the Pin\(^+\) reflection algebra in the Clifford convention;
- the exact one-sided throat connection coefficients;
- a nonzero generic mismatch for the constant reflection alone;
- the correct first-order gauge equation for the nonconstant transition;
- regular north/south parallel frames and finite pole limits in local Cartesian coordinates;
- the exact overlap cocycle (G_{NS}=e^{2\varphi J_{23}}) for the seam map;
- cancellation of the two local Spin central signs and single-valuedness of the Pin overlap lift.

| Claim | Status |
|---|---|
| Physical coframe transition \(P=\operatorname{diag}(1,-1,1,1)\) | **PROVED**, from \(x_-=-x_+\) |
| Pin\(^+\) lift \(p=\gamma^1\), \(p^2=I\) | **PROVED**, Clifford algebra |
| One-sided throat connection coefficients | **EXACT_CERTIFICATE**, inherited formulas evaluated at \(x=0\) |
| Constant \(P\) alone matches both inertial connections | **FALSE**, explicit mismatch |
| Path-ordered \(\Lambda_\Sigma=U_-PU_+^{-1}\) solves the matching equation | **PROVED**, flat-connection transport identity |
| Closed-form local seam transition solves all three matching equations | **PROVED**, flatness identities and closed-form integration; finite-difference regression |
| North/south angular atlas and SO(3) overlap cocycle | **PROVED**, explicit gauge transition |
| Spin overlap lift and (2\pi) monodromy | **PROVED**, local central signs cancel |
| One globally smooth single reference tetrad through the throat | **OPEN** |
| A globally smooth single reference tetrad through the throat | **OPEN** |
| Interface matter current and six Q6 involutions | **OPEN** |

**Conclusion.** The throat reflection and its Pin lift are fixed. The inertial connections require the nonconstant transition; it is now given in closed form, patched across regular north/south charts, and its Spin/Pin overlap monodromy is certified. This is the correct geometric bridge to compute next; it does not yet imply a physical charge-transfer law or six transformations of the 64 Q6 states.
