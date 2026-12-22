# Comparative audit of Jitterbug transformations: Fuller–Gray, Verheyen, Stuart–Clinton, and Gray–Stachel

**Status:** literature-grounded classification with exact numerical regression checks for the Gray milestones. This document distinguishes a continuous mechanism, a family of symmetry-defined dipolygonids, and a discrete polyhedral correspondence. They are not interchangeable.

## 1. Why this is an extension, not a duplicate of T275

T275 already contains a 26-plate visual atlas for the Q6/Jitterbug/C60/Möbius programme, including classic and extended Jitterbug plates, Jitterbug frame transport, C60 truncation, and the 600-cell. This note does not regenerate those plates. It adds a comparative taxonomy of transformation mechanisms and records which transitions are actually supported by published kinematics.

The T275 PR was merged into its stacked research base branch; that merge does not by itself establish that every T275 file is present on `main`. This audit is therefore self-contained and adds a separate research note plus lightweight regression tests.

## 2. Transformation families

### A. Fuller–Gray classical Jitterbug

The classical structure consists of eight congruent equilateral triangular panels connected at shared vertices. Its principal endpoints are the cuboctahedron (Vector Equilibrium) and the octahedron. Gray describes each panel as undergoing radial displacement together with rotation about its 3-fold axis. The three panel vertices move on a cylinder; the plane constraint cuts that cylinder in an ellipse. Four opposite pairs of panel axes give four cylinders.

Gray explicitly identifies intermediate icosahedral and regular-dodecahedral vertex configurations. The dodecahedral configuration is subtle: one Jitterbug has only 12 vertices, whereas the dodecahedron has 20. Gray states that five Jitterbugs are needed for a symmetric covering, giving 5×12=60 incidences; the pentagonal faces become pentagrams. This is a 60-count, but **not** the 60-vertex graph of the truncated icosahedron C60.

For the standard Gray parameterisation, with golden ratio \(\tau=(1+\sqrt5)/2\), the panel rotation from VE to the icosahedral phase is

\[
\gamma_I=\arccos\!\left(\frac{\tau^2}{2\sqrt2}\right)
=22.23875609\ldots^\circ.
\]

The rotation from VE to the regular-dodecahedral phase is

\[
\gamma_D=\arccos\!\left(
\frac{3(\tau+1/3)}{2\sqrt2\,\tau^2}
\right)
=37.76124392\ldots^\circ,
\]

and the associated ellipse-radius sweep is

\[
\theta_D=\arccos\!\sqrt{5/6}
=24.09484255\ldots^\circ.
\]

These are different angles: panel rotation \(\gamma\) and ellipse-radius sweep \(\theta\) must not be conflated.

### B. Gray's sub-octahedron extensions

Gray also studies continuations beyond the ordinary convex, non-interpenetrating phase. Two distinct extensions are described:

1. permit the triangular panels to change scale while forbidding interpenetration;
2. keep panel scale fixed but permit panels to interpenetrate.

These are different kinematic rules and produce different trajectories. The sub-octahedron zone contains further labelled phases, including a sub-VE and additional icosahedral/dodecahedral positions. They should be catalogued as separate branches, not silently folded into the ordinary cuboctahedron-to-octahedron path.

### C. Verheyen's dipolygonids

Verheyen's 1989 paper gives a symmetry-based definition of Jitterbug-like transformers and calls the resulting structures **dipolygonids**. Under that definition, the enumeration yields two infinite classes in dihedral symmetry groups and 20 types in tetrahedral, octahedral, and icosahedral symmetry groups.

This is not merely a list of alternative endpoint solids. Verheyen defines the generating polygon/dipolygon structure through rotational symmetry, equal edge lengths, and vertex paths related to intersections of circumscribed cylinders. The paper also distinguishes the symmetry group of the transformer from the symmetry group of the endpoint polyhedron. In particular, the classical Jitterbug has tetrahedral rotational symmetry \(A_4\), although its octahedral endpoint has more symmetry.

The 20-type count belongs to Verheyen's stated mathematical definition; it must not be interpreted as a count of all possible physical mechanisms or all arbitrary linkage motions.

### D. Stuart and Clinton transformations

Verheyen discusses Stuart's cuboctahedron-to-rhombicuboctahedron transformation, whose convex phase is restricted, and Clinton's transformations initiated from Platonic solids. Clinton's screw-axis construction describes vertex paths on intersections of cylinders and presents transformations involving tetrahedral, hexahedral, octahedral, dodecahedral, and icosahedral configurations.

These are related by a shared geometric vocabulary (rotational axes, cylinders, equal-edge polygonal panels), but they are not automatically one common linkage with the same constraints. Each needs its own state space, panel constraints, and singularity analysis.

### E. Antiprism computational cycle variants

The Antiprism `jitterbug` implementation exposes four cycle modes:

- full rotation;
- alternating between left- and right-handed octahedron stages;
- rolling between left- and right-handed octahedron stages;
- alternating between icosahedron stages.

It also supports lattice replication, lattice reversal, and fixing an opposing pair of triangles. These are useful reproducible combinatorial/kinematic variants. Software output is evidence of a specified construction, not by itself a proof that every option is a rigid-panel mechanical linkage.

### F. Gray–Stachel / Coxeter–Stott / Jessen branch

Keep this branch separate from the classical Fuller eight-panel Jitterbug. The Gray–Stachel family studies moving triangular panels with parameter-dependent geometry; the Coxeter–Stott family supplies a related coordinate/shape family; the Jessen orthogonal icosahedron appears as a distinguished geometric configuration in the research programme.

The known coordinate result at the Coxeter–Stott parameter \(t=1/3\) is an exact similarity of the 12-point vertex set to the standard Jessen coordinate set (and \(t=2/3\) gives the reflected orientation). This is a discrete coordinate identification, not yet a proof that the entire Jessen framework is reached by a finite, non-self-intersecting, rigid-panel motion along the Gray–Stachel mechanism.

The separate rank-29 rigidity computation leaves one non-Euclidean infinitesimal degree of freedom. That infinitesimal kernel is not a finite flex proof. A second-order compatibility test and a finite path are still required before describing Jessen as a mechanically traversed Jitterbug stage.

## 3. Dodecahedron, truncated icosahedron, and the 60-count

Three counts must remain distinct:

- A regular dodecahedron has 12 pentagonal faces, 20 vertices, 30 edges, and 120 flags.
- A truncated icosahedron has 60 vertices, 90 edges, 12 pentagons, and 20 hexagons. Its 20 hexagons correspond to the 20 triangular faces of the icosahedron before truncation; opposite hexagon pairs give 10 threefold axes.
- Gray's symmetric dodecahedral covering uses five 12-vertex Jitterbug copies, hence 60 vertex incidences. This does **not** identify the resulting overlay with the truncated-icosahedron C60 graph.

The truncated icosahedron's 10 threefold axes are natural comparison targets for the two projected Jessen C3 phase triples. But the present Jessen calculation establishes two balanced triples under one coordinate C3 action; it does not yet construct an A5-equivariant bijection between those triples and all ten C60 threefold axes.

## 4. What the current Jessen result does establish

For the selected coordinate 3-cycle around \((1,1,1)\), the two projected Jessen families give exact balanced triples:

\[
\sum_{i=0}^2 w_i=0,\qquad
w_i\cdot w_j=-\frac12|w_i|^2\quad(i\ne j),
\]

and likewise for the second family. The Gram matrix of the first triple is \(W=3I-J\), with spectrum \(\{0,3,3\}\). The polynomial

\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
\]

therefore acts on this Gram spectrum with eigenvalues \(1/2\) and \(9/16\). This is an exact spectral calculation. It does not derive the coefficients 120 and 240 from a map between H3 flags and Q6 squares.

## 5. Comparative matrix and open tests

| Family | Starting/ending configurations | Kinematic claim | Symmetry / status |
|---|---|---|---|
| Fuller–Gray | cuboctahedron ↔ octahedron; icosahedral and dodecahedral intermediate vertex phases | continuous motion of 8 rigid equilateral panels | tetrahedral rotational symmetry of the classical transformer |
| Gray sub-octahedron | continuation past the ordinary octahedron phase | variable-scale/no-interpenetration or fixed-scale/interpenetrating branches | two distinct extended rules |
| Verheyen | symmetry-defined polygonal/dipolygonal transformers | classified motion families | two infinite dihedral classes + 20 T/O/I types under his definition |
| Stuart | cuboctahedron ↔ rhombicuboctahedron | convex-phase transformation | octahedral rotational group |
| Clinton | transformations initiated from Platonic solids | screw-axis/cylinder-intersection paths | each construction requires its own constraints |
| Antiprism | four cycle modes plus lattice options | executable stage generator | computational model, not automatic rigidity certificate |
| Gray–Stachel/Jessen | octahedron/cuboctahedron family with Jessen coordinate landmark | continuous mechanism still to be certified | exact coordinate landmark; finite Jessen path OPEN |

### Required next exact audits

1. Recover Verheyen's 20 dipolygonid types and their group labels from the paper's figures/tables; do not infer names from the abstract alone.
2. Build one common representation for each family: vertices, panels, hinges, axes, constraints, parameter, and singular stages.
3. Compute the configuration-space dimension and rigidity rank along each path, distinguishing finite flexibility from infinitesimal mechanisms.
4. For the ten C60 threefold axes, test whether the Jessen C3 triples can be transported by a specified icosahedral group action. A count match or a single C3 subgroup is insufficient.
5. Only after these tests, seek a common incidence operator with H3 flags (120) and Q6 squares (240).

## 6. Sources

- R. W. Gray, *The Jitterbug Motion* (2002), especially pp. 1–5, 16–20, 23, 35, 42–44: https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf
- H. F. Verheyen, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250, DOI: https://doi.org/10.1016/0898-1221(89)90160-0
- J. D. Clinton, “Intersecting Cylinders and the Jitterbug,” *Bridges* (2004): https://archive.bridgesmathart.org/2004/bridges2004-345.pdf
- Antiprism, `jitterbug` program documentation: https://www.antiprism.com/programs/jitterbug.html
- E. A. Matsumoto and H. Segerman, “Geared Jitterbugs,” *Bridges* (2019): https://t.archive.bridgesmathart.org/2019/bridges2019-399.pdf

## Epistemic labels

- **EXACT_COORDINATE:** Jessen projected C3 Gram matrices and the two radii already audited in the preceding work.
- **LITERATURE_CLASSIFICATION:** Verheyen's dipolygonid counts and the named transformation families, as stated by the cited sources.
- **NUMERIC_REGRESSION:** Gray's golden-ratio angular milestones checked to stated precision.
- **OPEN:** common A5-equivariant transport from Jessen triples to the ten C60 axes; a unified mechanism; finite Jessen flex; derivation of the 120/240 coefficients from incidence.
