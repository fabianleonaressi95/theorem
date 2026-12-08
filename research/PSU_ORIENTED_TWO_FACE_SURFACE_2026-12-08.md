# PSU as one spherical surface with two oriented faces

**Status:** exact discrete geometry for a shared embedding; PSU physical interpretation remains a model hypothesis.

## 1. Geometric object

Let an oriented triangulated 2-surface be embedded by X: |K| -> R^3.
The two-sided surface is represented by the paired face bundle
K_hat = K x {+1,-1}, with projection pi(f,s)=f and involution
iota(f,s)=(f,-s). The involution obeys iota^2=1. The two labels are the
two local sides of one geometric support, not two disconnected spacetimes
or two independent embeddings.

For a face with ordered vertices (i,j,k), define
e1=Xj-Xi, e2=Xk-Xi, q_AB=e_A dot e_B,
A_f=|e1 x e2|/2, n_+=(e1 x e2)/|e1 x e2|, n_-=-n_+.
The opposite face ordering is (i,k,j). Therefore
q^-_AB=q^+_AB, A^-_f=A^+_f, n_-=-n_+.

## 2. Extrinsic geometry

With convention K_AB=e_A^mu e_B^nu nabla_mu n_nu, holding the embedding
and ambient connection fixed gives K^-_AB=-K^+_AB. This sign is
convention-dependent: if a source defines K with an additional minus sign,
both labels change accordingly. The intrinsic metric does not reverse.

If the physical PSU has finite wall thickness, inner and outer faces may
instead be distinct embeddings, e.g. radii R-h/2 and R+h/2. Their induced
metrics and areas need not agree. That is a different model requiring a
thickness parameter and radial identification map. This implementation is
the zero-thickness/shared-support case.

## 3. Meaning of the Z2 label

At this stage Q6_face = Q6 x Z2, where s=+1 and s=-1 label outer and
inner orientations of each surface configuration. The 64 Q6 states and
64=1+7+7+49 are unchanged. Each sector is duplicated on the two faces;
the 49 mixed modes are retained.

The old term mu(I-S) may be a phenomenological face-coupling ansatz, but
it is not automatically a PSU-Anti-Twin wormhole coupling. A separate
geometric gluing map and throat matching conditions are needed.

## 4. Frames, connections and spinors

A normal reversal is not generally an element of proper SO(3), nor is it
automatically an SU(2) gauge transformation. An adapted frame must be
rebuilt with the reversed normal while preserving the chosen ambient
orientation. The transformation may require a Pin lift, or a specified
proper Lorentz transformation combined with a tangent-frame convention.
It must not be silently encoded as an ordinary SU(2) link.

For a Lorentzian worldvolume, define coframes and independent connections
on each side:
g^(s)=eta_ab e_(s)^a tensor e_(s)^b,
T_(s)^a=de_(s)^a+omega_(s)^a_b wedge e_(s)^b.
Comparison requires a declared face identification and frame map Lambda_+-.
Only after that map is fixed can one define covariant jumps in coframe,
connection, torsion and spinor boundary data. Teleparallel R(omega)=0
and nonzero torsion are independent requirements; normal reversal proves
neither.

## 5. PSU-Anti-Twin and the throat

Keep distinct: (1) the two local sides of the same PSU surface; (2) the
two spacetime sectors l<0 and l>0; (3) the gluing/throat map at l=0.
The inner face can be an interface seen from the interior sector, but it
is not automatically identical to the whole Anti-Twin spacetime.
Identification requires matching conditions for induced metric, oriented
normal/extrinsic curvature, connection/holonomy, and matter or charge flux.
No throat solution is claimed here.

## 6. Implementation and tests

The module src/q6_oriented_two_face_surface.py computes paired oriented
triangles, areas, first fundamental forms, opposite unit normals and the
side-exchange involution. It also exposes the exact K -> -K sign rule for
supplied symmetric extrinsic-curvature data.

Tests cover shared support, intrinsic metric/area equality, opposite
normals, the involution, extrinsic-curvature sign, and invalid degenerate
faces.

**Not established:** finite-thickness shell geometry, curved Lorentzian PSU
embedding, PSU-Anti-Twin throat, Pin/Spin lift, Dirac boundary conditions,
polar charge transfer, induced gravity, or black-hole entropy.
