# Dossier 23 — Supplement A: observer-adapted electromagnetic/Majorana intertwiner

**Purpose:** replace the bare dimension-counting proposal by an explicit map, and state exactly the symmetry it does and does not preserve.

## A.1 Conventions

Work in an oriented orthonormal tetrad (e^0,e^1,e^2,e^3), signature ((+---)), volume form (e^{0123}). Write
[
F=E_i,e^0\wedge e^i+\frac12\epsilon_{ijk}B_i,e^j\wedge e^k.
]
With this convention,
[
* (E,B)=(B,-E),\qquad *^2=-1.
]
The electric and magnetic triples are measured relative to the unit timelike tetrad leg (u=e_0). They depend on that observer; they are not separately Lorentz-invariant fields.

Let (V_M=\mathbb R^6) have ordered basis (g_1,g_2,g_3,g_4,g_5,g_6), with
[
J_M(a,b)=(-b,a),qquad (a,b)\in\mathbb R^3\oplus\mathbb R^3.
]
This is exactly (J_Mg_i=g_{i+3}), (J_Mg_{i+3}=-g_i).

## A.2 Explicit observer-dependent map

Define
[
\boxed{\Phi_u(F)=(E,-B)
=E_i g_i-B_i g_{i+3}.}
]
Then
[
\Phi_u(*F)=\Phi_u(B,-E)=(B,E)
=J_M(E,-B)=J_M\Phi_u(F).
]
Therefore
[
\boxed{\Phi_u\circ *=J_M\circ\Phi_u.}
]
This is an exact fibrewise real-linear isomorphism, once the observer (u) and its spatial orthonormal triad are chosen.

For a duality angle (theta), the intertwining identity gives
[
Phi_u(F_theta)=exp(theta J_M) Phi_u(F),
qquad exp(theta J_M)=cos(theta) I+sin(theta) J_M.
]
On the associated complex fermion coordinates/operators
[
c_i=(gamma_i+i gamma_{i+3})/2,
]
the paired-plane rotation acts as (c_i -> exp(-i theta)c_i) in this convention. It is number-conserving and preserves fermion parity. This identifies the representation of the duality phase on the three paired modes; it does not identify photons with fermions or prove a dynamical coupling.

Equip the electromagnetic fibre with the observer-dependent positive metric
[
h_u(F,F)=|E_u|^2+|B_u|^2.
]
Then (Phi_u) is an isometry to the Euclidean metric on (V_M), and (J_M) is orthogonal. The map is equivariant under the spatial rotation subgroup (SO(3)_u\subset SO^+(1,3)) stabilizing (u), provided the three Majorana pair labels are equipped with the vector representation of that same (SO(3)_u).

**Important qualification:** the six Majorana generators in the existing Q6 Jordan–Wigner construction do not yet come with a demonstrated geometric (SO(3)_u) action. Equipping the pair index (i=1,2,3) with this vector action is a proposed additional structure, not an already certified Q6 symmetry.

## A.3 Why this is not a full Lorentz-equivariant Euclidean identification

The metric on bivectors induced directly by the Lorentz metric is indefinite:
[
q(F,F)=\frac12F_{ab}F^{ab}=|B|^2-|E|^2
]
(up to the conventional overall normalization of the 2-form inner product). Its signature is ((3,3)). The positive metric (h_u=|E|^2+|B|^2) is observer-dependent and is preserved by (SO(3)_u), not by boosts.

For a boost of rapidity (\chi) along the (x)-axis, with (\beta=\tanh\chi), one consistent active-field convention gives
[
E'_x=E_x,\quad B'_x=B_x,
]
[
E'_y=\gamma(E_y-\beta B_z),\quad
E'_z=\gamma(E_z+\beta B_y),
]
[
B'_y=\gamma(B_y+\beta E_z),\quad
B'_z=\gamma(B_z-\beta E_y),
\qquad \gamma=(1-\beta^2)^{-1/2}.
]
These transformations preserve (q=|B|^2-|E|^2) and (E\cdot B), but not (h_u). For example, (E_y=1), all other components zero, gives
[
h_u'=\gamma^2(1+\beta^2)>1=h_u
]
for every nonzero boost. Thus the Lorentz bivector representation is not a subgroup of (SO(6)) for the positive Euclidean Majorana metric.

This gives a sharp obstruction:

- **Allowed and constructed:** Hodge/Majorana complex-structure intertwining, observer by observer; spatial-rotation equivariance after specifying the triplet action.
- **Not allowed without changing the structure:** a faithful full (SO^+(1,3)) action by Euclidean-orthogonal transformations on the six Majorana generator space. The Lorentz group is noncompact; its nontrivial faithful bivector representation preserves a split ((3,3)) form, not a positive-definite form.
- **Possible alternative:** let the six-dimensional internal coefficient bundle carry the transported split metric and noncompact Lorentz action. But then its transformations are not automorphisms of the Euclidean Clifford algebra (Cl(6)) defined by (delta_{ij}). This is a different model and must not be silently identified with the existing Q6 Majorana algebra.

## A.4 Relation to the spinorial decomposition

After complexification, the Lorentz bivector representation splits into the two Hodge eigenspaces
[
\Lambda^2T^*M\otimes\mathbb C
=\Lambda^2_+\oplus\Lambda^2_-,
\qquad *F_\pm=\pm iF_\pm.
]
Each is complex dimension three and carries one of the two chiral spin-1 Lorentz representations ((1,0)) or ((0,1)), with the labels depending on conventions.

The observer map identifies the real six-dimensional bivector fibre with the underlying real space of three complex components. This explains the appearance of a complex triplet, but **does not** make the Lorentz spin-1 triplet a unitary (SU(3)) fundamental. (SL(2,\mathbb C)) is noncompact, whereas (SU(3)) is compact. A physical identification with the Q6 (SU(3)) action therefore requires an additional reduction/connection/constitutive structure; it does not follow from the common complex dimension three.

## A.5 Bundle and connection formulation

For a chosen unit timelike observer field (u), let (S_u=u^\perp\subset TM) be the spatial rank-three bundle. The observer-adapted electromagnetic bundle is
[
\Lambda^2T^*M\simeq S_u^*\oplus S_u^*,
qquad F\longmapsto(E_u,-B_u).
]
The natural candidate Majorana coefficient bundle is likewise
[
\mathcal V_M(u)=S_u^*\oplus S_u^*,
]
with (J_M(a,b)=(-b,a)). In this form (Phi_u) is canonical relative to (u), without choosing a global spatial triad. A local triad merely writes its components.

The Levi-Civita connection does not generally preserve the observer splitting if (u) varies. Its projected spatial connection and the observer's acceleration/rotation terms must be included. If (D^{EM}) is the induced connection on bivectors and (D^{M,u}) is the chosen connection on (\mathcal V_M(u)), the next condition is
[
D^{M,u}(\Phi_u F)=\Phi_u(D^{EM}F).
]
This equation is not automatic: it constrains the observer field and the internal connection. In a fixed inertial observer frame in Minkowski space, with the trivial spatial connection, it holds for constant frames; in curved spacetime or an accelerated/rotating observer congruence it must be checked explicitly.

## A.6 Consequence for Q6

The map (Phi_u) now supplies a concrete candidate identification of:
- the electric three-vector with the first Majorana triplet;
- minus the magnetic three-vector with the second Majorana triplet;
- Hodge duality with the Majorana complex structure (J_M).

What remains open is whether this observer-adapted (SO(3)_u) action and connection can be represented on the actual Q6 physical Pauli operators and transported through the existing CSS isometry without violating the code's stabilizer structure. In particular, do not claim that the six Q6 Majoranas already transform as a spatial vector triplet.

## A.7 Status

| Statement | Status |
|---|---|
| (Phi_u(E,B)=(E,-B)) is invertible | EXACT |
| (Phi_u* = J_MPhi_u) | EXACT |
| (Phi_u) is an isometry for (h_u=E^2+B^2) | EXACT |
| (h_u) is preserved by observer rotations | EXACT |
| (h_u) is preserved by boosts | FALSE (explicit counterexample) |
| Full Lorentz action is Euclidean-orthogonal on (V_M) | NO-GO |
| Q6 Majoranas carry the required observer (SO(3)) action | OPEN |
| Connection-compatible map in curved spacetime | OPEN |
| Transport to the 192 CSS physical qubits | OPEN |

## A.8 References

- R. M. Wald, *General Relativity*, University of Chicago Press (1984), treatment of differential forms and Maxwell fields.
- E. Gourgoulhon, *3+1 Formalism in General Relativity*, Springer (2012), observer/spatial decomposition and electromagnetic fields.
- J. B. Hartle, *Gravity: An Introduction to Einstein's General Relativity*, Addison-Wesley (2003), tetrads and local frames.
- D. Hestenes, *Space-Time Algebra*, Gordon and Breach (1966), observer-relative electric/magnetic decomposition in spacetime algebra.
- I. M. Benn and R. W. Tucker, *An Introduction to Spinors and Geometry with Applications in Physics*, Adam Hilger (1987), spin representations.
- F. W. Hehl et al., “General Relativity with Spin and Torsion: Foundations and Prospects,” *Rev. Mod. Phys.* 48 (1976), 393–416, tetrad and connection formalism.
