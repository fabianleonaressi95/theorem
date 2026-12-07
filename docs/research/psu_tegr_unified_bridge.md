# PSU–Q6–Hodge–TEGR: unified bridge status

Status: research synthesis, 2026-12.  Every claim below is tagged
CERTIFIED (exact/numerical certificate in repo), VERIFIED (reproducible
computation), ANSATZ (chosen, not derived), or OPEN.

## 1. The certified spine

```
Q6 vertex antipode A(h) = -h          [CERTIFIED: 32 pairs, no fixed pts]
        |
        v  (bit-complement is order-reversing -> orientation flip)
A1 = -P on edge 1-cochains             [CERTIFIED: A1^2=I, A1^T M1 A1=M1,
                                        [A1, FEEC Hodge-1 op]=0 @3.9e-16]
        |
        v
H^1 low eigenspace splits EXACTLY:     [CERTIFIED]
  triplet A (lambda=12/7) = odd sector
  triplet B (lambda=24/13) = even sector
        |
        v
PSU hourglass field cochains F_e=V.t   [VERIFIED: block-diagonal
  couple only within their parity      overlap, cross ~1e-14,
  sector; frame-dragging is pure odd   robust over seeds/lattice]
```

The #846 two-triplet decoupling is now EXPLAINED: it is the Z2
grading of an exact automorphism of the discrete Hodge Laplacian.
Not an accident, not a fine-tuning.

## 2. Corrections to earlier readings (fixed in 7f7d7cfa)

- The antipodal action on 1-cochains is SIGNED (A1=-P): parity labels
  swapped; magnitudes unchanged.
- V^c / V^r (common/relative) do NOT map to the triplets. The correct
  grading is even/odd under A1. Every PSU-derived cochain splits
  cleanly; only the parity components carry the correspondence.
- Energy ratio ||F_even||^2/||F_odd||^2 = 0.94 (this realization):
  near equipartition, NOT the #846 residual asymmetry. The residual
  energy excess lives in the fine-scale Gramian, a different object.

## 3. The TEGR/Levi-Civita reconciliation (framework, not yet built)

Levi-Civita and TEGR are two descriptions of ONE dynamics, linked by
the contortion K = omega - omega^0(e):

  LC:  T=0, R != 0          TEGR: R(omega)=0, T != 0
  Same field equations; actions differ by a boundary term.

The two triplets enter as candidate sectors of the TORSION/contortion
decomposition:

  K = K_+ + K_-,   A* K_pm = +/- K_pm   (parity condition)

This is ANSATZ: a map from the six HW modes to contortion components
must be constructed and checked for group actions. It is NOT yet an
intertwiner.

## 4. Gauge right/left vs Z2 parity: two DIFFERENT gradings

- Z2 parity (antipode) = the certified HW splitting. Spatial.
- Lorentzian self/anti-self-dual (chiral so(1,3)) = gauge L/R.
  For a real connection the two sectors are complex conjugate.

These coincide ONLY if an intertwining map J_pm: H_pm -> chiral
sectors is built and verified. OPEN. The Q6 two-sector spectral
mirror (audit_q6_two_sector_spectral_mirror) already provides
Gamma=sigma_z^otimes6 (unitary, +1) and Theta6 antiunitary involutions
on the SAME graph Laplacian -- candidate seeds for this intertwining.

## 5. Dirac monopole throat = gauge transition function

The hourglass throat is the natural locus for the two-patch
construction (Scapolo thesis: Dirac string is auxiliary):

  A_N on PSU lobe, A_S on Anti-Twin lobe,
  A_N - A_S = d chi on the equatorial overlap,
  F = dA globally single-valued.

Quantization int F = 2 pi n would be a REAL prediction if the throat
flux is computed from the PSU field. Currently: equatorial flux of
the model field = +0.15 (small, seed-dependent). OPEN.

## 6. Fluid-dynamical reading (references integrated)

Hodge decomposition of the velocity 1-form u^flat = d phi + delta beta
+ h gives the natural observables:

  vorticity varpi = d u^flat,   helicity H = int u^flat ^ d u^flat

The parity decomposition u^flat = u_+ + u_- lets helicity split into
H_+, H_- -- candidate order parameters distinguishing the sectors.
Spheromak/whistler links (helicity +/-), Hill vortex, spherical
Couette bifurcations, rotating-convection scale-by-scale flux:
these supply the DYNAMICAL tests (Navier-Stokes with rotation),
not the kinematics. All ANSATZ until the field solves an equation.

## 7. Perez hourglass / cuboctahedral O_h: second symmetry candidate

- Cuboctahedron: 12 vertices = 6 antipodal axes, O_h order 48.
- Icosahedron/IVM golden axes: I_h order 120, A_5 order 60.
- Both contain central inversion -> share the Z2 grading.

OPEN test: Gram matrices of the 6 cuboctahedral axes vs the 6 golden
axes; O_h-invariant cubic harmonics (projection over 48 ops);
whether O_h acts on the Q6 triplet spaces. Perez's own claims
(floor-quantized astronomy, torsion from g_rphi) are NOT adopted.

## 8. TDA / DTI / quantum TDA layer

- Combinatorial Hodge F = grad + curl + harm (Stanford LTR) is the
  same decomposition our cochains live in.
- Whitney 1-forms on tetrahedra (Nentchev thesis) = the correct
  interpolation for transferring continuous fields to cochains.
- DTI-style structure tensors Q_pm = sum w_i psi_i (x) (x) psi_i^T
  give local anisotropy diagnostics of the two sectors.
- Quantum TDA advantage claims: treat as OPEN; PRX-Quantum 2026
  hardness result covers a specific persistence problem only.

## 9. What would make this a theory (ordered)

1. Variational principle deriving the dipole kernel + Omega(l)       [OPEN]
2. Intertwiner: 6 HW modes -> contortion/torsion components         [OPEN]
3. Throat flux quantization int_Sigma F = 2 pi n                     [OPEN]
4. Lorentzian metric ds^2 with N(l), r(l), Omega(l) solving field
   equations; NEC status at throat                                   [OPEN]
5. O_h vs A_5 common-subgroup analysis                              [OPEN]
6. Persistent-homology stability of the two sectors under refinement [OPEN]

## 10. Honest bottom line

CERTIFIED: the two HW triplets are the exact Z2 parity sectors of an
exact symmetry of the FEEC Hodge-1 operator; PSU fields couple to
them block-diagonally.

NOT YET: that these sectors are torsion, gauge chirality, black/white
holes, or that any continuous equation is satisfied. The bridge is
structural and computational; every physical identification above
remains an ansatz awaiting an intertwiner or a field equation.
