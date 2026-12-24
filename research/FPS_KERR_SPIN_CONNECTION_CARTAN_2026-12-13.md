# FPS Kerr–Schild spin connection: Cartan audit

**Status: EXACT_CERTIFICATE intended for the torsion-free and Lorentz-compatibility identities of the Levi-Civita connection generated from the FPS Kerr–Schild coframe. OPEN for the full nonlocal field equations, a PSU–Anti-Twin throat solution, and a Q6-projected dynamical spectrum.**

## 1. Why this is the next correct calculation

The FPS nonlocal Kerr geometry is generally noncircular. The previously audited orthonormal coframe is Kerr–Schild-adapted, not a Carter principal tetrad. The next connection must therefore be computed from that coframe itself, rather than importing the vacuum Kerr Carter connection.

Let (E^a{}_mu) be the coframe matrix and (e_a{}^mu) its inverse. With signature (eta_{ab}=(-,+,+,+)),
[
g_{mu
u}=eta_{ab}E^a{}_mu E^b{}_
u.
]
The Levi-Civita spin connection follows from the tetrad postulate:
[
oxed{omega_mu{}^a{}_b
=E^a{}_
uleft(partial_mu e_b{}^
u+
Gamma^
u{}_{mulambda}e_b{}^lambdaight),}
]
where (Gamma^
u{}_{mulambda}) is calculated from this same metric. This fixes the connection convention and avoids silently mixing coordinate and orthonormal indices.

## 2. Cartan checks

The implementation checks the two defining identities:
[
T^a{}_{mu
u}=
2partial_{[mu}E^a{}_{
u]}+
2omega_{[mu}{}^a{}_b E^b{}_{
u]}=0,
]
and
[
omega_{mu ab}+omega_{mu ba}=0.
]
These are algebraic/differential identities of the Levi-Civita construction. They do not assert that the FPS metric solves the full infinite-derivative gravitational equations.

## 3. Spinorial operator and torsion separation

For a Dirac spinor the corresponding Levi-Civita operator is
[
mathcal D_mu^{m LC}=
partial_mu+rac14omega_{mu ab}^{m LC}gamma^{ab},
qquad gamma^{ab}=rac12[gamma^a,gamma^b].
]
An Einstein–Cartan or teleparallel extension is a different connection:
[
omega^{m full}=omega^{m LC}+K,
]
where (K) is contorsion (with the chosen index convention). Its axial/tensor irreducible components must come from a specified spin current or teleparallel prescription. They are not generated merely by changing the signs of the Kerr angular velocity in different octants.

## 4. What the octant signs do and do not mean

The local signed azimuthal directions previously used,
[
mathbf v_spropto(-s_y,s_x,0),qquad s_iin{pm1},
]
reverse in their Cartesian components as the octant labels change. The scalar FPS frame-dragging function remains a scalar and, at the symmetric representatives used in the earlier benchmark, is even in (y). Thus the sign changes belong to the pulled-back local direction/frame data, not to eight independently chosen signs for the scalar (omega_{m FPS}).

The previous signed (8\times8) kernel has 16 positive, 16 negative and 32 zero entries and rank 2. It lies in the mixed (7\otimes7) representation sector, but rank 2 is not 49 dynamical modes.

## 5. Q6 projection gate

A physically meaningful (64\times64) operator still requires a specified map from continuum tetrad/spinor data to the 64 Q6 states, a discrete inner product, and boundary/matching conditions at the two caps. Until these are defined, the projection (P\mathcal D P^\dagger) is **OPEN**. In particular, this audit does not claim that the 49 mixed modes survive as independent eigenmodes.

## 6. Reproduction

Run:
```bash
python scripts/audit_fps_kerr_spin_connection.py
python -m unittest tests.test_fps_kerr_spin_connection -v
```
The script writes `research/data/FPS_KERR_SPIN_CONNECTION_AUDIT_2026-12-13.json`.

## Reference

V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” *Symmetry* 15 (2023), 1771, DOI: 10.3390/sym15091771, arXiv:2308.00114.
