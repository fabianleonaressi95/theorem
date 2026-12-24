# From the Absolute Point to the Sphere, the Vesica and Football Dynamics

**Document type:** foundational research programme  
**Version:** 0.1  
**Scope:** axiomatic geometry, continuous spherical families, Euclidean constructions, icosahedral symmetry, Q6 encoding, and testable football hypotheses.

## Abstract

This document proposes a single mathematical narrative connecting five research layers:

1. a distinguished point and the primitive relations needed to build geometry;
2. straightedge-and-compass constructions and the Euclidean metric;
3. the continuous family of circles on a sphere, including the Vesica piscis, the \(\sqrt3\) section and the golden section;
4. discrete structures—supergolden substitution, icosahedral symmetry and the 64-state Q6 configuration space;
5. a testable model of a football, its directional response and its trajectories.

The logical order is important. A distinguished point alone does not imply a metric, a line, a circle, a sphere or a physical law. Each additional structure is introduced explicitly. Exact geometric identities are separated from conjectural correspondences and experimental hypotheses. In particular, no identification between the 49 mixed Q6 modes and football directions is assumed.

## 1. Status vocabulary

Every claim in this programme must carry one of the following labels.

- **AXIOM:** a primitive assumption adopted to define the mathematical framework.
- **DEFINITION:** a stipulated mathematical object or observable.
- **THEOREM / EXACT:** a statement proved from the stated axioms and definitions.
- **CONSTRUCTION:** a finite procedure using the admitted geometric operations.
- **HYPOTHESIS:** a conjectural bridge or a prediction to be tested.
- **NUMERIC:** a result supported by a finite numerical computation, with method and tolerance recorded.
- **EXPERIMENTAL:** a result supported by measured data and a reproducible protocol.
- **OPEN:** a question for which no proof or adequate test is currently supplied.

A claim may have more than one label at different stages. A numerical fit is not a theorem; a geometric analogy is not an intertwining map; a successful model fit is not by itself a causal explanation.

## 2. Primitive geometric language: point, relation, line and circle

### A0 — Distinguished point

**AXIOM.** There is a nonempty set \(\mathcal P\) of points and a distinguished element \(P_0\in\mathcal P\).

The term *absolute point* refers here to the distinguished primitive \(P_0\). It is not, by itself, a claim that the point is an absolute object in a physical spacetime. Nor does A0 imply that any other point exists.

### A1 — Distinguishability and incidence

**AXIOM.** The framework admits a relation \(X\ne Y\) for distinct points and, when Euclidean geometry is intended, a line-incidence relation.

**A1-E (Euclidean incidence).** Through any two distinct points there passes exactly one line.

This is an adopted Euclidean incidence axiom, not a consequence of A0.

### A2 — Metric

**AXIOM.** A distance function
\[
d:\mathcal P\times\mathcal P\longrightarrow[0,\infty)
\]
is supplied and satisfies:
\[
d(X,Y)=d(Y,X),\quad d(X,Y)=0\iff X=Y,
\]
\[
d(X,Z)\le d(X,Y)+d(Y,Z).
\]

When the intended geometry is Euclidean, the metric is the ordinary Euclidean metric. A metric is additional structure: it is not generated merely by naming a point.

### A3 — Straightedge operation

**AXIOM / CONSTRUCTION RULE.** Given two distinct constructed points, the straightedge operation constructs their unique joining line.

The ideal straightedge has no marked length. It supplies incidence, not measurement.

### A4 — Compass operation

**AXIOM / CONSTRUCTION RULE.** Given a constructed centre \(O\) and a constructed positive length \(r\), the compass constructs the circle
\[
\mathcal C(O,r)=\{X:d(O,X)=r\}.
\]

The circle is a locus, not merely a drawn stroke. Its construction presupposes a metric and a way to transfer the length \(r\).

### A5 — Intersection and closure

**AXIOM / CONSTRUCTION RULE.** Intersections of constructed lines and circles may be admitted as new constructed points whenever the relevant intersections exist. Tangency is treated as a multiplicity-two limiting intersection when algebraic intersection multiplicity is needed.

This rule does not guarantee that arbitrary intersections exist or that every real coordinate is constructible.

### A6 — Euclidean continuity

**AXIOM.** The Euclidean line and plane satisfy the chosen continuity and order axioms. For the analytic model used below, the coordinate field is \(\mathbb R\), with its usual completeness.

This assumption is what allows continuously varying offsets and radii. It is stronger than the finite closure rules of straightedge and compass.

### A7 — Three-dimensional Euclidean space

**AXIOM.** The ambient space is \(\mathbb R^3\) with inner product
\[
\langle x,y\rangle=x_1y_1+x_2y_2+x_3y_3
\]
and norm \(\|x\|=\sqrt{\langle x,x\rangle}\).

The sphere with centre \(O\) and radius \(R>0\) is
\[
S^2_R(O)=\{x\in\mathbb R^3:\|x-O\|=R\}.
\]

**Logical checkpoint.** A0 is the ontological starting point of the narrative. A1–A7 are the additional assumptions required to obtain Euclidean geometry and its continuous spherical model. The construction is therefore an explicit axiomatisation, not a derivation of all geometry from one point.

## 3. The continuous family of spherical circles

For a unit vector \(n\in S^2\) and a signed offset \(h\) with \(|h|<R\), define
\[
C_R(n,h)=\{x\in S^2_R(0):\langle n,x\rangle=h\}.
\]

The intersection is a circle of radius
\[
\boxed{r(h)=\sqrt{R^2-h^2}.}
\]

This follows by decomposing \(x=hn+y\), where \(y\perp n\):
\[
\|x\|^2=h^2+\|y\|^2=R^2
\quad\Longrightarrow\quad
\|y\|^2=R^2-h^2.
\]

As \(h\) varies over \((-R,R)\), the radius varies continuously over \((0,R]\). The two limiting offsets \(h=\pm R\) give tangent points, not nondegenerate circles. There are infinitely many circles even if the sphere's symmetry group is finite: the family is parameterised by the continuous pair \((n,h)\), with \(n\) on the unit sphere and \(|h|<R\).

The formula often written for a unit sphere,
\[
r=\sqrt{1-h^2},
\]
is the special case \(R=1\). It is a section-radius law, not a claim that the expression \(\sqrt{1-h^2}\) alone generates every real number by finite Euclidean construction.

## 4. Vesica piscis as the same right-triangle geometry

Take two equal circles of radius \(R\), with centres separated by \(d\), where \(0<d\le2R\). Their common chord is perpendicular to the line of centres and bisected by it. The half-chord \(a\) satisfies
\[
a^2+(d/2)^2=R^2.
\]
Therefore
\[
\boxed{L_{\rm V}(d)=2\sqrt{R^2-\frac{d^2}{4}}.}
\]

Compare this with a spherical section at offset \(h=d/2\):
\[
r_{\rm sph}(d/2)=\sqrt{R^2-\frac{d^2}{4}}.
\]
Hence the exact identity
\[
\boxed{L_{\rm V}(d)=2r_{\rm sph}(d/2).}
\]

The Vesica common chord is the diameter of the corresponding spherical section. This is the exact geometric bridge: the two constructions share the same right-triangle relation.

### 4.1 Continuous range and inverse

With \(x=d/R\),
\[
\frac{L_{\rm V}}R=\sqrt{4-x^2},\qquad 0<x\le2.
\]
The function is continuous and strictly decreasing on this interval. Its range is \([0,2)\). The value \(2\) is only the limit as \(d\to0^+\), where the two circles coincide and the common chord is no longer distinguished. At \(d=2R\), the circles are externally tangent and \(L_{\rm V}=0\).

For every \(0\le L<2R\),
\[
\boxed{d=\sqrt{4R^2-L^2}.}
\]

Thus a continuous parameter traverses every chord length in the indicated interval. This does **not** mean every real is straightedge-and-compass constructible from rational initial data. Continuous parametrisation and finite Euclidean constructibility are different notions.

### 4.2 The canonical \(\sqrt3\) configuration

At centre separation \(d=R\),
\[
L_{\rm V}(R)=2\sqrt{R^2-R^2/4}=\sqrt3R.
\]

The value \(\sqrt3\) is therefore one distinguished point in a continuous family, not the only value generated by the geometry.

## 5. Golden section and superaurea scale

Let
\[
\varphi=\frac{1+\sqrt5}{2},\qquad \varphi^2=\varphi+1.
\]
It follows that
\[
1-\varphi^{-2}=\varphi^{-1}.
\]

On the unit sphere, choose the section offset \(h=1/\varphi\). Its radius is
\[
r=\sqrt{1-\varphi^{-2}}=\frac1{\sqrt\varphi}.
\]
For radius \(R\), this becomes
\[
h=\frac R\varphi,\qquad r=\frac R{\sqrt\varphi}.
\]

The Vesica representation of the same spherical section is obtained with \(d=2R/\varphi\), and its common chord is
\[
L_{\rm V}=\frac{2R}{\sqrt\varphi}.
\]

This is a second distinguished parameter value in the same continuous family as the canonical \(\sqrt3\) configuration. The two configurations are not identical.

### 5.1 Supergolden substitution

Let \(\psi>1\) be the real root of
\[
\psi^3-\psi^2-1=0.
\]
Then
\[
\psi^2(\psi-1)=1,
\qquad
\boxed{q=\psi-1=\psi^{-2}.}
\]

For a reference radius \(R_0\), define the continuous interpolation
\[
r(t)=R_0q^t=R_0\psi^{-2t},\qquad t\ge0,
\]
and choose the spherical offset
\[
h(t)=\pm\sqrt{R_0^2-r(t)^2}.
\]
Then \(r(t)^2+h(t)^2=R_0^2\) identically. Integer values \(t=n\) recover the discrete sequence \(R_0q^n\).

The golden section is crossed when \(r(t_*)=R_0/\sqrt\varphi\), namely
\[
\boxed{t_*=\frac{\ln\varphi}{4\ln\psi}.}
\]
This is an exact real parameter. It is not asserted to be an integer substitution step or a finite straightedge-and-compass construction.


### 5.3 Straightedge-and-compass boundary

Starting from rational coordinates and the ordinary Euclidean straightedge-and-compass rules, constructible real numbers lie in towers of quadratic field extensions. Therefore \(\sqrt3\) and \(\varphi=(1+\sqrt5)/2\) are constructible. The real root \(\psi\) of \(x^3-x^2-1\) is not constructible by these rules: the polynomial has no rational root and is irreducible over \(\mathbb Q\), so \([\mathbb Q(\psi):\mathbb Q]=3\), which is not a power of two.

This distinction is central to the programme. The Euclidean apparatus constructs the canonical Vesica and the golden section; the superaurea scale is introduced algebraically and then continuously interpolated. The interpolation does not turn \(\psi\) into a straightedge-and-compass constructible number.

### 5.2 Substitution matrix

For the substitution
\[
A\mapsto AC,\qquad B\mapsto A,\qquad C\mapsto B,
\]
use column count vectors in the ordered basis \((A,B,C)\). The incidence matrix is
\[
M=\begin{pmatrix}
1&1&0\\
0&0&1\\
1&0&0
\end{pmatrix},
\qquad
\det(\lambda I-M)=\lambda^3-\lambda^2-1.
\]
Its Perron eigenvalue is \(\psi\).

The scalar interpolation \(r(t)\) uses the algebraic contraction \(q=\psi^{-2}\). It does **not** yet provide a geometric representation or an intertwiner from the full substitution matrix \(M\) to transformations of circle configurations. That construction remains OPEN.

## 6. Icosahedral symmetry: finite group acting on a continuum

Represent a spherical circle by \(C_R(n,h)\). A rotation \(U\in SO(3)\) acts by
\[
U C_R(n,h)=C_R(Un,h).
\]
An isotropic change of offset or radius commutes with rotations because it does not privilege a direction \(n\).

The rotational icosahedral group \(I\) is a finite subgroup of \(SO(3)\) of order 60. A fivefold rotation \(P_5\in I\) satisfies
\[
P_5^5=\mathrm{id}.
\]

There is no contradiction between a finite group and infinitely many spherical circles. The group acts on a continuous configuration space; a finite orbit of one circle is only one orbit inside that space.

**EXACT:** rotational equivariance of the isotropic spherical family.

**OPEN:** a nontrivial coupling between the superaurea substitution \(M\) and a fivefold icosahedral element \(P_5\), beyond their separate algebraic and symmetry properties. Equivariance alone does not prove that the two operators are the same or share a nontrivial spectrum.

## 7. Q6 as a discrete configuration layer

Define
\[
Q6=T\times T,\qquad |T|=8,\qquad |Q6|=64.
\]
Relative to a distinguished reference element in each factor, the state space splits as
\[
\boxed{64=1+7+7+49.}
\]
The four summands are: reference-reference; non-reference in the first factor only; non-reference in the second factor only; and the \(7\times7\) mixed sector.

This decomposition is an exact combinatorial count. It does not by itself identify the 49 mixed states with 49 spherical circles, 49 physical modes or football directions.

A proposed geometric/experimental encoding must specify a map
\[
\Phi:\mathcal X_{\rm obs}\longrightarrow Q6,
\]
where \(\mathcal X_{\rm obs}\) is a precisely defined space of observed configurations. The map must state:
1. what an observation is (position, orientation, panel state, trajectory segment, or another defined feature);
2. how the six binary coordinates are assigned;
3. how the two trigram factors are distinguished;
4. which symmetries \(\Phi\) is required to preserve;
5. how collisions or non-unique encodings are handled.

Until such a map is given and audited, the Q6/continuum relation is a research hypothesis, not a bijection or theorem.

## 8. Football: geometry, observables and falsifiable hypotheses

### 8.1 Separate the ideal surface from the real ball

An ideal truncated icosahedron has 12 regular pentagons, 20 regular hexagons, 60 vertices and 90 edges. At each vertex the face angles sum to
\[
108^\circ+120^\circ+120^\circ=348^\circ,
\]
leaving a spherical angular defect of \(12^\circ\). This is an exact property of the ideal polyhedron.

A manufactured football is not automatically a perfect truncated icosahedron or a perfect sphere. Panel seams, material, inflation, deformation, manufacturing pattern and measurement resolution must be recorded. The ideal polyhedron is a reference model, not a substitute for measurement.

### 8.2 Kinematic state

For a tracked ball, define its centre position \(x(t)\), orientation \(U(t)\in SO(3)\), translational velocity \(v(t)\), and angular velocity \(\omega(t)\). A minimal state is
\[
X(t)=(x(t),U(t),v(t),\omega(t)).
\]
The ball trajectory is a time-dependent curve in physical space. Its dynamics are distinct from the static geometry of the panel network.

A first translational model is
\[
m\dot v=mg+F_{\rm drag}+F_{\rm Magnus}+F_{\rm contact},
\qquad \dot x=v.
\]
The force terms must be estimated or measured; the equation is a modelling framework, not a claim that the geometry alone determines the motion.

### 8.3 Operational definition of directional centres

To make the proposed three-centre observation testable, define a directional response field
\[
A(n;\delta),\qquad n\in S^2,\quad \delta=d/R_b,
\]
where \(R_b\) is the measured effective ball radius and \(A\) is a pre-registered observable. Examples include a measured distribution of outgoing velocity directions under a controlled set of impacts, or a panel-orientation response under a specified loading protocol.

A *directional centre* is to be defined as a local maximum of \(A(\cdot;\delta)\) that:
- exceeds a fixed, pre-registered prominence threshold;
- is separated from other maxima by a fixed angular resolution;
- is stable under the stated resampling or measurement uncertainty.

Let \(N_{\rm dir}(\delta)\) be the resulting number of maxima. This definition makes the count operational; the choice of \(A\), threshold and resolution must be fixed before examining the result.

### 8.4 Football hypotheses

- **H-F1 — Three-centre Vesica hypothesis.** Under a specified and reproducible ball geometry and measurement protocol, the canonical normalized separation \(\delta=1\) is associated with \(N_{\rm dir}(1)=3\).
- **H-F2 — Directional variation.** The count or strength of directional maxima changes systematically as \(\delta\) is varied around 1. The stronger monotonic prediction—more centres for \(\delta<1\), fewer for \(\delta>1\)—is a separate, more restrictive hypothesis and must not be assumed from the Vesica formula.
- **H-F3 — Icosahedral organisation.** The measured directional response has correlations with the rotational symmetry axes or panel geometry of the ball that exceed an appropriate isotropic or randomized control.
- **H-F4 — Q6 encoding.** A reproducible map \(\Phi\) encodes selected observed ball configurations in Q6 and preserves explicitly stated structural properties.
- **H-F5 — Mixed-sector relevance.** The 49 mixed Q6 modes explain a measurable component of the response better than simpler baseline models. This requires out-of-sample comparison; a count of 49 alone is not evidence.

All H-F1–H-F5 are **HYPOTHESIS / OPEN** until tested. They are not consequences of the circle-section theorem.

### 8.5 Minimum experimental protocol

1. Measure the ball radius, panel layout, seam geometry, mass, pressure and orientation reference.
2. Define the control variable \(\delta\) geometrically and specify how it is varied without confounding other variables.
3. Pre-register the directional response \(A\), peak threshold, angular resolution and uncertainty method.
4. Collect repeated measurements at \(\delta=1\) and at values on both sides of 1.
5. Include isotropic and randomized-orientation controls.
6. Estimate \(N_{\rm dir}(\delta)\), peak strengths and uncertainty intervals.
7. Test the icosahedral correlation against controls.
8. Only after these steps, test whether a Q6 encoding improves predictive performance on held-out observations.

The experiment should distinguish a static panel-geometry effect from aerodynamic effects, spin, impact conditions, surface roughness and player-imposed initial conditions.

## 9. Dependency graph: what follows from what

\[
\begin{array}{c}
A0\ \text{distinguished point}\\
\downarrow\ \text{requires added incidence and metric axioms}\\
A1\text{--}A7\ \text{Euclidean space}\\
\downarrow\\
\text{spherical sections and Vesica identity}\\
\downarrow\ \text{special parameter choices}\\
\sqrt3,\ \varphi,\ \text{continuous scale interpolation}\\
\end{array}
\]

The icosahedral group, the substitution matrix, Q6 and football dynamics are additional structures. Their bridges to the continuous geometry must be established by explicit maps, equivariance identities or experiments. They do not follow merely from the existence of the sphere.

## 10. Claim register

| ID | Claim | Status | What would upgrade it |
|---|---|---|---|
| G-01 | A distinguished point exists | AXIOM | Adopted primitive |
| G-02 | Euclidean metric and incidence are available | AXIOM | State the chosen Euclidean axiom system |
| G-03 | Sphere section radius is \(\sqrt{R^2-h^2}\) | EXACT | Direct proof in §3 |
| G-04 | Vesica chord equals spherical-section diameter | EXACT | Direct proof in §4 |
| G-05 | Canonical Vesica gives \(\sqrt3R\) | EXACT | Substitute \(d=R\) |
| G-06 | Golden section gives \(r=R/\sqrt\varphi\) | EXACT | Use \(\varphi^2=\varphi+1\) |
| G-07 | Superaurea interpolation crosses golden radius at \(t_*\) | EXACT | Algebraic and logarithmic identity in §5 |
| G-08 | Isotropic spherical family is rotation-equivariant | EXACT | Rotation action in §6 |
| G-09 | Full substitution is geometrically represented by \(P_5\) | OPEN | Construct and verify an intertwiner |
| G-10 | Q6 has \(1+7+7+49\) reference decomposition | EXACT | Product count |
| G-11 | Q6 49-sector corresponds to spherical/football modes | OPEN | Define and audit \(\Phi\) |
| F-01 | Ideal truncated icosahedron has 12 pentagons and 20 hexagons | EXACT | Polyhedral incidence count |
| F-02 | Football response has three centres at \(\delta=1\) | HYPOTHESIS | Reproducible directional measurements |
| F-03 | Directional count varies monotonically across \(\delta=1\) | HYPOTHESIS | Pre-registered sweep and controls |
| F-04 | Icosahedral axes predict response anisotropy | HYPOTHESIS | Compare with randomized controls |
| F-05 | Q6 mixed modes improve football predictions | OPEN | Explicit encoding and held-out validation |

## 11. Immediate research programme

**Phase A — Axiom audit.** Decide whether the point \(P_0\) is intended as a purely mathematical distinguished point, a physical reference point, or both. Keep these interpretations separate. Fix the exact Euclidean axiom system used.

**Phase B — Geometry certificate.** Maintain a short, machine-checkable script for the Vesica/sphere identities, golden-section identities and superaurea crossing. Numerical checks corroborate implementation; the proofs remain analytic.

**Phase C — Discrete/continuous map.** Specify the circle configuration space, the action of the icosahedral group, and a candidate map to Q6. Test equivariance and injectivity only where mathematically meaningful.

**Phase D — Football observables.** Define the directional response field and measurement protocol before fitting the three-centre hypothesis.

**Phase E — Model comparison.** Compare a geometric isotropic baseline, an icosahedral-anisotropy model and a Q6-encoded model on held-out data. Report uncertainty and negative results as well as positive results.

## 12. Central statement

The programme's unifying idea is not that every structure is already the same object. It is that a distinguished primitive, supplemented by explicit relational and continuity axioms, supports a Euclidean construction system; that system contains a continuous family of spherical sections in which the Vesica, \(\sqrt3\) and the golden section are exact distinguished configurations; discrete symmetries and substitutions may act on this continuum; Q6 may encode selected configurations; and football measurements can test whether any of these structures has dynamical or predictive significance.

The rigorous bridge currently established is the Euclidean one:
\[
\boxed{
L_{\rm Vesica}(d)=2r_{\rm sphere}(d/2).
}
\]
The bridges from that identity to the superaurea substitution, the icosahedral spectrum, Q6's 49 mixed modes and football directional response remain explicitly stated research hypotheses until their maps or experiments are supplied.
