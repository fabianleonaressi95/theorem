# PSU–Anti-Twin: no-go theorem for a radial minimally coupled scalar doublet

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the stress identities and the two no-go statements under the explicitly stated restricted ansatz. This is not a proposed microscopic PSU action.

## 1. Restricted matter ansatz

Take two real scalar fields (Phi=(phi_+,phi_-)^T), both depending only on proper radial distance (l), with action
[
S_m=-int d^4x,eleft[
rac12 K_{AB}g^{mu
u}D_muPhi^A D_
uPhi^B+V(phi_+,phi_-)
ight],
]
where
[
K=egin{pmatrix}k_d&k_o\k_o&k_dend{pmatrix},qquad
D_muPhi=partial_muPhi+gA_mu JPhi,qquad
J=egin{pmatrix}0&-1\1&0end{pmatrix}.
]
For the radial audit set (A_l=0) and assume no toroidal scalar/gauge gradients. Exchange acts as
[
Phimapsto SPhi,quad A_mumapsto-A_mu,quad
S=egin{pmatrix}0&1\1&0end{pmatrix},
]
so (SJS=-J) and (SKS=K). The potential must satisfy (V(phi_+,phi_-)=V(phi_-,phi_+)).

This restriction is explicit: adding toroidal flux, vector stress, nonminimal curvature/torsion couplings, or additional fields changes the stress tensor and lies outside this no-go.

## 2. Scalar stress and the healthy-kinetic NEC obstruction

With (X=K_{AB}phi'^Aphi'^B), direct variation with respect to the metric gives
[
ho=rac X2+V,quad
p_l=rac X2-V,quad
p_x=p_y=-rac X2-V.
]
The field-space eigenvalues are (k_d+k_o) and (k_d-k_o). If (K) is positive semidefinite, then (Xge0), and
[
ho+p_l=Xge0.
]
But the exact ultrastatic T² geometry requires
[
kappa(ho+p_l)=
-rac{r_0^2(R+2r)}{r^4(R+r)}<0
]
for every finite (l). Therefore a healthy minimally coupled radial scalar doublet cannot support even the radial null projection of the required source.

## 3. Stronger anisotropy obstruction, independent of kinetic signature

The same radial scalar ansatz has
[
p_x-p_y=0
]
identically, regardless of whether (K) is positive, indefinite, or degenerate. The reconstructed T² source instead requires
[
oxed{
kappa(p_x-p_y)=
-rac{Rr_0^2}{r^4(R+r)}<0
}
]
for every (R>0) and finite (l). Thus even allowing a ghost/indefinite scalar kinetic matrix does not fix the missing transverse anisotropy. The restricted radial doublet is ruled out as a complete source for two independent reasons.

## 4. What a viable extension must add

Any candidate PSU–Anti-Twin microscopic sector must be varied from an action and reproduce all four stress components, not only the energy density. At minimum it must evade both obstructions:
1. supply a negative radial null projection;
2. generate unequal torus pressures.

Possible mathematical mechanisms include anisotropic vector/flux sectors or nonminimal torsion/curvature couplings, but none is asserted here to be the physical PSU model. Their field equations and stability must be derived separately.

## 5. Reproducibility

Run:
```bash
python scripts/audit_psu_anti_twin_matter_ansatz.py
python -m unittest tests.test_psu_anti_twin_matter_ansatz
```

| Statement | Status |
|---|---|
| Radial-doublet stress identities | `EXACT_CERTIFICATE` |
| Healthy kinetic matrix implies radial NEC | `PROVED` under the ansatz |
| Radial doublet has equal transverse pressures | `PROVED` under the ansatz |
| Incompatibility with the required T² source | `PROVED` for (R>0) |
| Microscopic PSU–Anti-Twin action | `OPEN` |
