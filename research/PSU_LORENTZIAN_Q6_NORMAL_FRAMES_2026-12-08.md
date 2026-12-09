# PSU: Lorentzian Q6 surface normals in a common tetrad

**Status: exact Minkowski benchmark and numerical consistency tests.** This PR closes the first part of the gap identified in the normal-bundle bridge: null normals are now derived from surface tangent planes rather than passed as unrelated arrays. The edge transport and coframe differences are generated in the same global Cartesian tetrad.

## Construction

At each Q6 vertex, provide two independent spacelike world-surface tangent vectors (E_A^mu), (A=1,2), in Minkowski signature ((-+++)). For a seed vector (v^mu), project it into the Lorentzian orthogonal complement of the tangent plane:
[
P_perp v=v-E_A(G^{-1})^{AB}(E_Bcdot v),qquad
G_{AB}=E_Acdot E_B.
]
Project a future timelike seed to obtain a unit timelike normal (u^2=-1). Project a spacelike seed and remove its (u)-component to obtain (s^2=+1), (ucdot s=0). Then
[
ell=(u+s)/sqrt2,qquad n=(u-s)/sqrt2,
]
so (ell^2=n^2=0), (ellcdot n=-1), and both are orthogonal to the two tangent vectors. The code checks all these conditions numerically.

## Common tetrad and transport

The calibration case uses one global Cartesian orthonormal tetrad on flat Minkowski spacetime. Its inertial spin connection and edge Lorentz transport are zero and identity, respectively. Coframe edge vectors are the event differences (e_{ij}=X_j-X_i). Therefore triangle Lorentz holonomy is exactly the identity and the transported coframe closure defect vanishes for closed event-space triangles.

This is an important null test: the implementation must not manufacture curvature, torsion, or angular momentum in a flat inertial benchmark. A nontrivial value in this test would indicate a frame/transport inconsistency.

## Scope and next extension

This is not yet a Kerr benchmark. It does not include a rotating tetrad, its inertial spin connection, a curved metric, horizon boundary conditions, or Komar normalization. Nor does it derive a dynamical source of relative rotation. The next step is a Kerr-like covariant tetrad calculation in which the same tetrad/spin-connection pair feeds both the Lorentz edge transport and the normal-bundle projection, followed by an independent Komar comparison.

**Epistemic labels**
- **Exact:** Lorentzian Gram projection and null-frame normalization, given spacelike tangent planes and admissible seeds.
- **Exact in benchmark:** flat Cartesian tetrad transport, triangle flatness, and zero coframe closure defect.
- **Not established:** curved PSU geometry, Kerr/Komar calibration, nonzero gravitational torsion, induced gravity, black-hole entropy, or spontaneous rotation.
