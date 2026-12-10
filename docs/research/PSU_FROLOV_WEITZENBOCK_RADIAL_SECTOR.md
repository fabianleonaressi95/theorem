# PSU–Anti-Twin: Frolov matching and Weitzenböck radial-sector construction

Date: 2026-12-10

**Status:** `EXACT_CERTIFICATE` for the two-dimensional radial tetrad identities below; `CONDITIONAL` for the two-ended lapse matching; `OPEN` for the full anisotropic PSU tetrad, its source action, Green kernel, nonlocal energy matrix, and any physical Q6 transition operators.

This note deliberately starts from the PSU construction already recorded in
`docs/research/psu_black_white_regular_throat.md` and `docs/research/q6_psu_vesica_kristall_bridge.md`. It does not replace the toroidal PSU sector by a spherical wormhole and does not identify a Q6 basis vector with a physical field without a map.

## 1. Two-ended geometry and Frolov matching datum

Use proper radial distance \(l\), with PSU at \(l<0\), Anti-Twin at \(l>0\), and the throat at \(l=0\). Write the radial-time metric sector as
\[
 ds^2_{(2)}=-N(l)^2dt^2+dl^2,\qquad N(l)>0
\]
on a static patch. In the full geometry, \(N\) is the lapse to be matched across the throat. If the two asymptotic regions use distinct normalizations, retain them:
\[
 N_\pm(l)=\alpha_\pm^0\sqrt{1-2\varphi_\pm(l)}.
\]
Continuity of the induced time metric at the matching surface requires
\[
 \boxed{\alpha_+^0\sqrt{1-2\varphi_+}
 =\alpha_-^0\sqrt{1-2\varphi_-}.}
\]
This is a matching condition, not an equation determining the lapse profiles. A junction model must additionally specify the normal derivatives / extrinsic curvature and any surface stress tensor.

The already-recorded PSU/Anti-Twin split remains
\[
 g^\pm=g^c\pm g^r.
\]
The candidate exchange \((t,l)\mapsto(-t,-l)\) is a background involution only when the corresponding parity conditions on \(g^c,g^r\) and matter data hold. It is not inferred from the tetrad calculation below.

## 2. A controlled Weitzenböck calculation: the radial-time block

Choose the orthonormal coframe
\[
 e^0=N(l)\,dt,\qquad e^1=dl,
 \qquad \eta_{ab}=\mathrm{diag}(-1,+1).
\]
For this two-dimensional block only, choose the zero inertial spin connection
\(\omega^a{}_{b}=0\). The inverse frame is
\(e_0{}^t=N^{-1}\), \(e_1{}^l=1\). With the convention
\[
 \Gamma^\rho{}_{\nu\mu}
 =e_a{}^\rho\big(\partial_\mu e^a{}_\nu
                  +\omega^a{}_{b\mu}e^b{}_\nu\big),
 \qquad
 T^\rho{}_{\mu\nu}
 =\Gamma^\rho{}_{\nu\mu}-\Gamma^\rho{}_{\mu\nu},
\]
the only nonzero connection coefficient is
\[
 \Gamma^t{}_{t l}=\frac{N'}{N},
\]
and the only independent torsion component is
\[
 \boxed{T^t{}_{l t}=\frac{N'}{N}.}
\]
The Weitzenböck curvature of this connection vanishes identically. These statements are checked by exact symbolic differentiation in
`scripts/audit_psu_frolov_weitzenboeck.py`.

**Scope restriction:** the zero-spin-connection gauge above is valid as the chosen radial-time block model. It is not a license to set the inertial spin connection to zero in a spherical or toroidal orthonormal frame. For the full four-dimensional construction, the tetrad and inertial spin connection must be specified together, with flatness \(R^a{}_{b}(\omega)=0\), so that local Lorentz covariance is respected.

## 3. Where the PSU toroidal triplet enters — and where it does not yet enter

Preserve the exact anisotropy data
\[
 A_1=\frac1r,\qquad A_2=\frac1{R+r},\qquad
 A_3=\frac{R}{r(R+r)},\qquad A_1=A_2+A_3.
\]
At \(R/r=1/2\), the ratio is \(A_1:A_2:A_3=3:2:1\).

These \(A_i\) are inverse-length quantities. They are not, by themselves, tetrad scale factors. A full coframe must provide a geometrically defined map from the three anisotropy profiles to three independent spatial coframe legs (or to their connection/shape data). Until the spatial coordinates, periods, and that map are fixed, no four-dimensional torsion components or torsion scalar are assigned to the triplet.

A permissible next ansatz is
\[
 e^0=N(l,x)\,dt,\quad e^1=dl,\quad
 e^2=E^2{}_A(l,x)\,dx^A,\quad
 e^3=E^3{}_A(l,x)\,dx^A,
\]
with a specified two-dimensional toroidal chart \(x=(x^1,x^2)\), nondegenerate spatial coframe, and a flat inertial spin connection. The functions \(E^a{}_A\) must be derived from the PSU geometry rather than reverse-engineered to force a desired torsion law.

## 4. Frolov-type Green operator: definition before evaluation

A Green kernel is not determined by the lapse-matching equation alone. Fix a spatial slice \(\Sigma\), a positive measure \(d\mu_\Sigma\), a differential operator \(\mathcal L_\Sigma\), and boundary conditions at both asymptotic ends and at the throat. Only then define
\[
 \mathcal L_{\Sigma,x}G_\Sigma(x,y)
 =\frac{\delta_\Sigma(x,y)}{\sqrt{h(x)}}
\]
(or the corresponding invariant delta convention).

For a specified 64-mode family \(\{\psi_A\}_{A=1}^{64}\), the projected kernel matrix is
\[
 M_{AB}
 =G\iint_{\Sigma\times\Sigma}
 \psi_A(x)G_\Sigma(x,y)\psi_B(y)
 \,d\mu_\Sigma(x)d\mu_\Sigma(y).
\]
It is symmetric only if \(\mathcal L_\Sigma\), its domain, and boundary conditions make the Green operator self-adjoint. Positivity requires the corresponding positivity property of \(\mathcal L_\Sigma^{-1}\). Neither property is assumed automatically.

The previously requested decomposition
\[
 64=1+7+7+49
\]
is preserved as a bookkeeping decomposition of the mode space. No numerical \(M_{AB}\), eigenvalue, self-energy, or timescale is reported until \(\mathcal L_\Sigma\), \(G_\Sigma\), \(\psi_A\), and their normalization are explicitly supplied.

## 5. Variational and dynamical gate

A reduced action must be specified before a canonical Hamiltonian or six transition operators can be derived. The minimum data are:

1. the four-dimensional tetrad \(e^a{}_\mu\) and inertial spin connection \(\omega^a{}_{b\mu}\);
2. the matter action and the PSU/Anti-Twin source current;
3. the teleparallel gravitational action and boundary term convention;
4. the throat junction conditions and asymptotic lapse normalizations;
5. the spatial operator \(\mathcal L_\Sigma\), Green boundary conditions, and normalized 64-mode basis;
6. the symplectic form / canonical momenta of the reduced modes.

Only after variation and constraint reduction can one define \(H_{\rm eff}\). Candidate discrete maps \(S_i\) must then be derived as symmetries of that action and tested against
\[
 S_i^2=1,\qquad [S_i,H_{\rm eff}]=0,
 \qquad [S_i,S_j]\stackrel{?}=0.
\]
The six maps are not consequences of the number 64 or of a choice of six bit flips.

For a teleparallel formulation, distinguish the flat Weitzenböck spin connection from torsion: \(R^a{}_b(\omega)=0\) does not imply \(T^a=0\). Also distinguish curvature holonomy from torsional/translation closure defects. A flat connection may still have global holonomy on a non-simply-connected domain; a local plaquette rule must be defined from the actual bundle and transport.

## 6. Status ledger

| Claim | Status | Reason |
|---|---|---|
| Radial-time tetrad connection and torsion component above | `EXACT_CERTIFICATE` | Exact symbolic identities for the stated coframe and gauge |
| Vanishing curvature of the radial-time Weitzenböck connection | `EXACT_CERTIFICATE` | Direct exact computation |
| Two-ended lapse matching equation | `CONDITIONAL` | Induced-metric continuity, not a solved field equation |
| \(A_1=A_2+A_3\) and \(3:2:1\) at \(R/r=1/2\) | `EXACT_CERTIFICATE` | Algebraic identity from the preserved PSU ansatz |
| Full toroidal tetrad and inertial spin connection | `OPEN` | Spatial chart/coframe map not specified |
| Frolov Green kernel and \(M_{AB}\) | `OPEN` | Operator, domain, measure, and boundary conditions missing |
| PSU effective action/Hamiltonian and six physical involutions | `OPEN` | No reduced variational system or canonical map yet |
| Physical identification with the kernel-64 source / Q6 incidences | `OPEN` | Source supplies scale ratio \(4^3=64\), not incidence data |

## 7. Reproducible audit

Run:
\[
\texttt{python scripts/audit\_psu\_frolov\_weitzenboeck.py}
\]
The audit checks only the radial-time tetrad identities and the exact toroidal triplet identity. It intentionally does not output a fictitious four-dimensional torsion scalar, Green matrix, or physical transition law.
