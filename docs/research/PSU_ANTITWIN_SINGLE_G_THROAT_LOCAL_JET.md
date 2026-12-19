# PSU–Anti-Twin: single physical g-throat local jet

## Purpose

This audit tests the branch left open by the simultaneous-throat flare-out obstruction in #1553. At the selected point (l=0), the physical (g) metric has a strict areal-radius minimum, while the auxiliary (f) metric is regular and has a nonzero areal-radius slope. No condition (R_f'(0)=0) or (R_f''(0)>0) is imposed.

Metrics and convention:
[
ds_g^2=-N_g(l)^2dt^2+dl^2+R_g(l)^2dOmega^2,
]
[
ds_f^2=-N_f(l)^2dt^2+L_f(l)^2dl^2+R_f(l)^2dOmega^2,
]
[
G(g)+mu_g^2V(X)=0,qquad
G(f)+mu_f^2widetilde V(X^{-1})=0,
]
with positive principal square-root eigenvalues
[
X=mathrm{diag}(x_t,x_l,x_Omega,x_Omega),qquad
widetildeeta_n=eta_{4-n}.
]

## Bianchi constraint at a nonstationary f-sector crossing

At a reflection-symmetric (g)-throat, (N_g'=R_g'=0). The radial Bianchi identity from #1544 becomes
[
P x_trac{N_f'}{N_f}+2Qrac{R_f'}{R_g}=0,
]
where
[
P=-eta_1+2eta_2x_Omega-eta_3x_Omega^2,qquad
Q=-eta_1+eta_2(x_t+x_Omega)-eta_3x_tx_Omega.
]
For (P x_t
e0), this fixes the logarithmic lapse slope (N_f'/N_f) in terms of (R_f'). Crucially, it does not force (R_f'=0).

The (f)-sector radial Einstein equation must retain its nonstationary terms:
[
G^l{}_l(f)=
rac{2N_f'R_f'}{N_fL_f^2R_f}
+rac{(R_f')^2}{L_f^2R_f^2}
-rac1{R_f^2}.
]
It is not the simultaneous-throat expression (-1/R_f^2).

## Explicit local data

The audit uses
[
x_t=rac12,quad x_l=1,quad x_Omega=rac12,quad
(eta_0,ldots,eta_4)=(1,0,-1,-2,1),
]
[
b_g=1,quad L_f=1,quad mu_g^2=2,quad mu_f^2=5,quad
R_f'=rac1{2sqrt3}.
]
The Bianchi identity gives
[
rac{N_f'}{N_f}=-rac2{sqrt3}.
]
The second derivatives fixed by the temporal/angular equations are
[
R_g''=rac14,qquad rac{N_g''}{N_g}=-rac34,
]
[
R_f''=-rac{17}{6},qquad rac{N_f''}{N_f}=-rac{26}{3}.
]
At the same point:
[
R_g'=0,quad R_g''>0;qquad R_f'=rac1{2sqrt3}
e0.
]
All six diagonal field-equation residuals (three per metric), the independent (f)-radial constraint, the (g)-radial throat balance, and the radial Bianchi residual vanish to numerical floating-point tolerance in the audit.

## Epistemic status

**EXACT_LOCAL_ALGEBRAIC_CONSTRUCTION / NUMERICALLY_CROSS_CHECKED** for the declared finite Taylor jet and convention. The rational input data and closed-form derivatives give an explicit local consistency witness. The Python tests check the component evaluator and residuals.

**OPEN:** existence of a global solution obtained by integrating away from this point; regularity up to both asymptotic ends; asymptotic vacuum conditions; geodesic completeness; perturbative stability; derivation of (eta_n) and (mu_{g,f}) from PSU; and a continuum lift of the finite Q6 Anti-Twin connection.

This is not a global PSU wormhole solution and does not invalidate the simultaneous-throat no-go in #1553. It realizes a different branch: only the physical (g) metric has a throat at this point.
