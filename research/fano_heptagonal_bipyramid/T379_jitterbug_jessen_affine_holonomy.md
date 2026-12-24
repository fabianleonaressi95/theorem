# T379 — Jitterbug/Jessen interfaces and an exact affine-holonomy prototype

**Status:** EXACT_CERTIFICATE for the abstract affine model below; NUMERIC for angle comparisons; GEOMETRIC_REALIZATION_OPEN.

## 1. Why this is a separate layer

T378 / PR #1931 proves the barycentric susceptibility identities for the regular heptagonal bipyramid. Its displacement field is a coboundary, hence its circulation is zero. T379 does not alter that theorem.

The merged T309 audit explicitly leaves the identification of the Extended Jitterbug with Jessen geometry open. T301 certifies only two Stachel/Jessen vertex-set landmarks (t=1/3 direct and t=2/3 reflected); it does not certify the full 20-face rigid linkage or a Jessen-induced transport. We therefore use those works as geometric interfaces and do not claim that they already induce the connection constructed here.

## 2. Exact cyclic screw ansatz on the bipyramid 1-skeleton

Let Q be rotation about the polar axis by 2π/7. Thus Q^7=I and Q e_z=e_z. Let ε be a rational parameter.

On each positively oriented equatorial edge e_i=(v_i,v_{i+1}), assign the affine transport
\[
G_i=(Q,\tfrac{\varepsilon}{7}e_z)\in SE(3).
\]
On each spoke assign the identity transport. Reverse-oriented edges carry inverse transports. This is a deliberately specified discrete connection; it is not asserted to be the Levi-Civita connection of the embedded polyhedron or to have been derived from a Jitterbug hinge.

For affine maps (R,a), composition is
\[
(R,a)(S,b)=(RS,a+Rb).
\]
Because Q fixes e_z, the seven equatorial transports compose exactly:
\[
G_0G_1\cdots G_6
=(Q^7,\sum_{i=0}^6\tfrac{\varepsilon}{7}Q^i e_z)
=(I,\varepsilon e_z).
\]
Therefore the equatorial cycle has identity rotational holonomy and translational holonomy
\[
\boxed{b_{\rm Burgers}=\varepsilon e_z.}
\]
It is nonzero exactly when ε≠0.

This is not the coboundary of a globally single-valued vertex displacement: if it were, the sum around the equatorial cycle would vanish. The edge transports are independent connection data, not differences of vertex positions.

## 3. Face-level translational defect

Orient each northern face so its boundary traverses the equatorial edge positively, and each southern face with the opposite equatorial orientation. Since the two spokes carry identity transports, the translational parts of the triangular affine holonomies are
\[
T(F_i^+)=+\tfrac{\varepsilon}{7}e_z,\qquad
T(F_i^-)=-\tfrac{\varepsilon}{7}e_z.
\]
Thus every face has a nonzero local translational defect for ε≠0, while the sum over all fourteen coherently oriented faces is zero. Summing the seven northern face defects gives ε e_z, agreeing with the equatorial Burgers vector.

The rotational parts of individual face holonomies are Q or Q^{-1}; the equatorial product has rotational part I. We do not identify the face defect with a continuum torsion tensor without an additional coframe and a discrete Cartan definition. Here “discrete torsion/Burgers” means the explicitly defined translational part of affine face/cycle holonomy.

## 4. Singer equivariance

Let the Singer generator act by i↦i+1 on equatorial edges and by Q on spatial frames. Since
\[
Q(Q,\tfrac{\varepsilon}{7}e_z)Q^{-1}
=(Q,\tfrac{\varepsilon}{7}e_z),
\]
the edge assignment is invariant under the C7 action. The Burgers vector is axial and fixed by Q.

This establishes C7-equivariance of the ansatz. It does **not** establish equivariance under the full Fano automorphism group GL(3,2), nor does it identify the 7-cycle with Fano incidence.

## 5. Relation to Jitterbug and Jessen

The existing repository results give useful but limited inputs:

- T309: an audited piecewise Extended Jitterbug coordinate model and exact algebraic landmarks; Jessen/Vesica/600-cell global identifications remain open.
- T301/T276E: exact Stachel/Jessen vertex-set similarity at t=1/3 (direct) and t=2/3 (reflected), with tracked parameters τ=π/6 and τ=π/2. Full 20-face linkage and Jessen monodromy remain open.
- T301 also distinguishes the standard uniform snub-cube twist (about 16.46756°) from the octagonal half-step 22.5°.

Consequently, T379 supplies an exact C7-symmetric affine connection prototype onto which a future Jitterbug/Jessen-derived hinge transport could be compared. The missing map is explicit: a coordinate-level assignment from each bipyramid edge/face frame to a Jitterbug/Jessen body/hinge frame, together with a proof that its induced relative motions equal the G_i above (or a corrected family).

## 6. Angle audit: do not conflate conventions

The octagonal half-step is exactly
\[
22.5^\circ=\pi/8,\qquad \tan(\pi/8)=\sqrt2-1.
\]
The Stachel/Jessen tracked parameters in T301 are τ=π/6 and τ=π/2 at t=1/3 and t=2/3, respectively. They are not equal to π/8.

The standard uniform snub-cube twist in T301 is
\[
\theta_{\rm snub}=\arctan\frac{\tau_T-1}{\tau_T+1},
\quad \tau_T^3-\tau_T^2-\tau_T-1=0,
\]
numerically about 16.46756°, and is also distinct from 22.5°.

For the previously discussed exact expression arccos(sqrt(6/7)), direct evaluation gives approximately 22.20765430°, not 22.23875609°. It too is distinct from 22.5°. This is only an angle comparison; no common reference frame or geometric identification is asserted.

## 7. Exact and open claims

| Claim | Status |
|---|---|
| Seven-step affine holonomy equals (I, ε e_z) | EXACT_CERTIFICATE |
| Burgers vector is nonzero iff ε≠0 | EXACT_CERTIFICATE |
| C7/Singer cyclic equivariance of the ansatz | EXACT_CERTIFICATE |
| Face translational defects are ±ε e_z/7 | EXACT_CERTIFICATE |
| The ansatz is induced by Jitterbug hinge kinematics | OPEN |
| The ansatz is induced by Jessen's 20-face linkage | OPEN |
| Full GL(3,2) Fano equivariance | OPEN |
| Continuum/discrete Cartan torsion identification | OPEN |
| Bochner–Weitzenböck identity for the modified connection | OPEN |

## 8. Reproduction

Run:
\`\`\`sh
python3 -m unittest tests.test_t379_jitterbug_jessen_affine_holonomy -v
python3 scripts/audits/t379_jitterbug_jessen_affine_holonomy.py
\`\`\`

The audit uses only the Python standard library. Exact claims are checked with rational arithmetic and a symbolic C7 exponent; floating-point trigonometry is used only for the angle comparison.
