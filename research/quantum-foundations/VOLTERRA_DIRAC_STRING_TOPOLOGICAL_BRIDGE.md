# From Volterra defects to the Dirac string: a topological bridge

## Purpose and status

**Status: DERIVED structural comparison; discrete monopole realization OPEN.**

This note extends the discrete-elasticity prototype with the question most
relevant to Pietro Scapolo's thesis, *La stringa di Dirac è reale?* It does
not identify an elastic dislocation with a magnetic monopole. It isolates
the common mathematical issue: local field descriptions, holonomy, and
global obstruction data must be kept distinct.

The present PR implements only the periodic elastic differential prototype.
No discrete (U(1)) monopole bundle, integral Chern class, or Dirac
quantization computation has yet been implemented or numerically certified.

## 1. Two different defects and two different cohomological degrees

### 1.1 Volterra dislocation

Let (eta^a) denote the elastic distortion (or, geometrically, a
coframe-like translational field). For a closed loop (gamma) linking a
dislocation line, the Burgers vector is
[
 b^a(\gamma)=\oint_\gamma \beta^a.
]
In a distributional description, the dislocation density is the
translational defect (torsion in a suitable Cartan-geometric formulation).
The nonzero Burgers circuit records translational holonomy around a
codimension-two defect.

The current finite-difference module has not yet implemented this
distributional/topological sector: it implements compatible strain and
Saint-Venant incompatibility on a periodic grid. A nonzero Burgers class
requires a punctured/relative domain or an explicitly represented defect
core and linking cycle.

### 1.2 Dirac monopole

For a magnetic monopole,
[
 \mathbf B=g_m\frac{\hat r}{r^2},\qquad
 F=g_m\sin\theta\,d\theta\wedge d\phi,\qquad
 \int_{S^2}F=4\pi g_m.
]
There is no globally regular vector potential on the enclosing sphere when
the flux is nonzero. On north and south patches one may choose
[
 A_N=g_m(1-\cos\theta)\,d\phi,\qquad
 A_S=-g_m(1+\cos\theta)\,d\phi,
]
so that on the overlap
[
 A_N-A_S=2g_m\,d\phi.
]
For a field of minimal electric charge (q_{\min}), the transition function is
[
 t_{NS}(\phi)=\exp(i,2q_{\min}g_m\phi).
]
Its single-valuedness around the equator gives
[
 c_1=\frac{q_{\min}}{2\pi}\int_{S^2}F
 =2q_{\min}g_m\in\mathbb Z.
]
The invariant datum is the first Chern class of the (U(1)) bundle, not
the location of a chosen Dirac string in a singular-potential description.

## 2. What is analogous, and what is not

| Volterra elasticity | Dirac monopole |
|---|---|
| Burgers circuit around a dislocation line | Flux through a sphere enclosing a monopole |
| Translational holonomy / Burgers vector | (U(1)) bundle holonomy and first Chern class |
| Torsion/dislocation density in a Cartan description | Magnetic curvature (F) |
| Choice of cut surface used in a Volterra construction | Choice of Dirac string in a singular gauge |
| Nonzero translational defect data | Integral (U(1)) topological charge |

The analogy is structural, not an equality of objects. A dislocation is
linked by a one-cycle and carries translational holonomy; a monopole is
detected by a two-cycle and carries an integral (U(1)) characteristic
class. Their coefficient groups and cohomological degrees differ.

A Volterra cut surface is a construction used to encode a displacement
discontinuity. A Dirac string is a singular-gauge device for representing
a nontrivial monopole bundle by a potential on a cut domain. In a regular
two-patch Wu--Yang description, the string is absent from the physical
field; the transition function remains.

## 3. A discrete (U(1)) formulation to build

Let (K) be a cell complex representing a spatial region with a small ball
around the candidate monopole removed, and let (S_h^2) be an oriented
closed cellular surface linking the removed ball.

A lattice gauge field is represented locally by edge variables
[
 U_e=\exp(iq_{\min} A_e)\in U(1).
]
For an oriented face (f), its plaquette holonomy is
[
 U_f=\prod_{e\subset\partial f}U_e^{[f:e]}.
]
On overlapping local trivializations, edge variables are related by vertex
gauge transformations and patch transition data. A nontrivial monopole
bundle cannot be represented by one globally regular potential in a
single global trivialization.

The desired discrete topological invariant is the integer
[
 n=\frac{q_{\min}}{2\pi}\int_{S_h^2}F_h\in\mathbb Z,
]
where (F_h) must be defined with a consistent branch/patch prescription
and the integrality must be certified from the transition cocycle (or an
equivalent integral cellular/Čech construction). Merely summing principal
arguments of plaquette variables without controlling branch cuts is not a
proof of integrality.

A robust implementation should therefore store:
1. local edge potentials or (U(1)) link variables on each patch;
2. transition functions on patch overlaps;
3. their integer winding on the overlap cycle;
4. the induced integral (2)-cocycle / first Chern class;
5. the flux pairing with the enclosing cellular (2)-cycle.

The topology must be built on a punctured or relative complex. The full
cubical six-cube is contractible and has no nontrivial (H^2) monopole
class. The Q6 2-skeleton must not be substituted for the full cube without
specifying its actual geometric realization, cycles, and boundary maps.

## 4. A concrete comparison programme

The proposed research sequence is:

1. **Elastic side:** construct a punctured cellular domain, a discrete
   translational connection, and a linking-loop Burgers pairing. Verify
   that the defect-free compatibility identity holds away from the core
   and that the circulation is stable under refinement.
2. **Gauge side:** construct a cellular (U(1)) bundle using two patches
   on an enclosing sphere. Encode the transition function and compute its
   winding exactly.
3. **Common language:** compare holonomy and characteristic data while
   preserving the distinction between (H^1)-type loop data for the
   dislocation and (H^2(S^2;\mathbb Z)) for the monopole.
4. **Q6 test:** only after choosing a punctured/relative Q6-derived complex,
   compute its integral cohomology and determine whether it supports the
   required linking (2)-cycle and nonzero Chern class.
5. **Physical interpretation:** distinguish the gauge-dependent Dirac
   string from the gauge-invariant monopole flux and Chern number.

## 5. Questions for scientific discussion with Pietro Scapolo

1. Is the thesis's treatment of the string best formulated as a singular
   gauge choice on a cut domain, or can the relevant argument be stated
   entirely in terms of the north/south bundle transition?
2. Which normalization of (q), (g_m), (F), and the Wilson phase is
   used throughout, so that the condition (2qg_m\in\mathbb Z) is
   unambiguous?
3. Would a cellular/Čech implementation of the transition function's
   winding be a useful computational test of the distinction between the
   unphysical string and the physical Chern class?
4. Which aspects of the field-angular-momentum discussion depend on
   distributional treatment of the string, and which survive in a
   two-patch formulation with no physical string?

These are questions for discussion, not claims that the thesis is wrong or
that the present elastic code has solved the monopole problem.

## 6. Deliverable and falsifiable acceptance criteria

A future discrete monopole module should not be considered complete until it
passes all of the following:

- the transition function is single-valued exactly when its winding is an
  integer;
- the computed first Chern number is independent of gauge-patch choices;
- moving the singular Dirac string does not change the flux/Chern number;
- the same construction gives zero Chern number for a globally trivial
  test bundle;
- refinement preserves the integer invariant;
- the punctured/relative cellular chain complex and its integral cohomology
  are explicitly documented.

Until those tests exist, the Dirac/Q6 connection remains **OPEN**.
