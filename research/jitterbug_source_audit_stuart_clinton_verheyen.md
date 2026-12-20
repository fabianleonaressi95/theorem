# Source audit II: Stuart, Clinton/NASA, and Verheyen

**Scope.** This note records what can be supported from accessible primary-source records and source-derived text. It deliberately separates directly verified statements from secondary-source reconstruction. It does not claim to have transcribed the full Stuart scan or all twenty Verheyen types.

## 1. Duncan Stuart: the transformation is broader than a moving polyhedron

Bibliographic identification:
- Duncan R. Stuart, “Polyhedral and Mosaic Transformations,” *The Student Publications of the School of Design*, vol. 12, no. 1 (1963), pp. 2–28.
- The item is catalogued by NC State University Libraries. Clinton's 2004 paper independently cites this publication and states that Stuart extended the Jitterbug concept to face-, edge-, and vertex-connected transformations of regular and semi-regular polyhedra.

 The source reproducing and discussing Stuart's ideas used for the detailed transcription is Robert E. Williams, *The Geometrical Foundation of Natural Structure: A Source Book of Design*, Chapter 6, §6-5, pp. 216–220. It describes two distinct transformation mechanisms:
1. a rotation-translation operation in which a face rotates about its axis and translates along it;
2. a connectivity-changing operation in which some vertices remain connected while others disengage and reconnect later.

Williams explicitly cites Stuart (1963) at the two-dimensional reconnection example and attributes the broader polyhedral rotation-translation theory to Stuart. The earlier attribution of this passage to Arthur Loeb is withdrawn.

The same Williams passage gives a concrete polyhedral sequence:
\[
\{3,4\}\longrightarrow\{3,5\}
\longrightarrow (3,4)^2
\longrightarrow\{4,3\}.
\]
The intermediate form is described as a mid-phase between the initial and final regular polyhedral configurations. The source explains that triangular faces are removed at the compound/intermediate stage and square faces are positioned to obtain the final cube.

**Epistemic limit:** this is a secondary-source reconstruction, not a page-by-page transcription of Stuart's 1963 original. The NC State catalogue confirms the bibliographic item, and Clinton independently confirms Stuart's broader face/edge/vertex programme, but the complete transformation diagrams and exact constraints still need direct scan inspection.

### Why this matters for Q6
A transformation that disconnects and reconnects vertices is not a continuous path in a fixed graph. It is better represented as a path through a *stratified family of incidence structures*: within each stratum the incidence graph is fixed; at transition strata, the combinatorial type changes. This is a more faithful bridge to incidence operators than pretending all stages are one fixed graph.

## 2. Clinton: distinguish the NASA report from the later Bridges model

### 2.1 NASA CR-1735 (1971)

NASA's record identifies:
- Joseph D. Clinton, *Advanced Structural Geometry Studies, Part II: A Geometric Transformation Concept for Expanding Rigid Structures*;
- NASA Contractor Report CR-1735, published 1 September 1971;
- 147-page report, public-use status.

The NASA technical abstract, reproduced in the NASA literature index, says the study concerns geometric transformations of tessellation and polyhedral forms for expandable structures. It lists five broad concepts:
1. telescoping;
2. folding;
3. fan;
4. umbrella;
5. variable geometry.

This is a wider engineering taxonomy than the Jitterbug alone. The report should not be described as five Jitterbug mechanisms: the five are expandable-structure concepts.

### 2.2 Clinton, “Intersecting Cylinders and the Jitterbug” (Bridges 2004)

The accessible paper provides a much more specific model:
- five double-face models based on the tetrahedron, hexahedron, octahedron, dodecahedron and icosahedron;
- every face has an exterior and an interior copy;
- vertex connections alternate between interior and exterior layers;
- each face rotates about a central face axis while translating along that axis;
- interior and exterior faces rotate in opposite senses;
- vertex paths lie on intersections of cylinders and are elliptical.

The paper gives:
\[
b^2x^2+c^2y^2=c^2b^2,
\qquad
c=\frac{b}{2\cos\alpha},
\]
where b is the cylinder radius (ellipse semi-minor axis), c the ellipse semi-major axis, and alpha half the original polyhedron's dihedral angle. It also identifies a 360-degree cycle through closed, open and enfold states.

**Key distinction:** NASA CR-1735 is a general expandable-structure report; the 2004 Bridges paper is a specific double-face screw-axis construction. They are related historically and conceptually, but not identical models.

## 3. Verheyen: formal definition recovered, enumeration still incomplete

The MaRDI/zbMATH review gives the following definition.

Let A be a rotation in R^3. Write gen(A) for its cyclic group and r_A for its axis. For a point P, the orbit of the segment [P,A(P)] under gen(A) forms a regular polygon.

If gen(A) has finite order s, choose a smallest-angle generator R (central angle 2π/s). Express A=R^d with 1≤d<s and choose d≤s−d. Then:
- d is the polygon density;
- m=s/d is the polygonal value.

Now take two rotations A,B with axes satisfying:
\[
r_A\cap r_B=\{0\}.
\]
Their polygons based at the same P form a dipolygon. Let:
\[
G=\langle A,B\rangle.
\]
The orbit of the base dipolygon under G is the dipolygonid.

This formal definition explains why the classification is not a list of endpoint polyhedra: the objects are generated by two rotations, their polygon densities, their axes and the group orbit.

Verheyen's 1989 article abstract explicitly reports:
- two infinite classes in dihedral symmetry groups;
- twenty types in tetrahedral, octahedral and icosahedral symmetry groups.

**Open:** the twenty individual types, their parameter values and their figure/table labels have not yet been transcribed from the 1989 paper. We must not invent this list.

## 4. A useful connection: fixed graph versus changing incidence

The sources suggest three mathematically different kinds of transformation:

| Type | What changes continuously? | What stays fixed? | What may change discretely? |
|---|---|---|---|
| Fuller–Gray rigid-panel mechanism | panel poses and hinge angles | panel/hinge incidence | geometric shape |
| Clinton double-face screw model | face rotation and axial translation | alternating interior/exterior connection rule | geometric state |
| Stuart mosaic/polyhedral transformation | face motions within stages | incidence inside a stage | vertex/edge/face incidence at reconnection stages |
| Verheyen dipolygonid | rotational placement of generating polygons | group-generated construction rule | symmetry type / polygon density |

This gives us a clean route toward Q6:
- encode each fixed-incidence stage by a graph or cell complex;
- encode transitions between stages by incidence-changing maps or correspondences;
- keep the continuous configuration parameters separate from the discrete combinatorial state;
- only then define a block operator acting on the direct sum of stage spaces.

A candidate abstract object is a stratified configuration space:
\[
\mathcal X=\coprod_{\sigma\in\Sigma}\mathcal X_\sigma,
\]
where each stratum \(\mathcal X_\sigma\) has a fixed incidence type, and transition data connect strata with different incidence structures. This is a proposed formalisation, not a theorem from Stuart or Clinton.

## 5. Presentation decision

For Wednesday, the strongest defensible set is:

1. **Fuller–Gray:** one continuous rigid-panel family; state the hinge model and its mobility caveat.
2. **Stuart:** broader face/edge/vertex and mosaic transformations; emphasize that incidence can change between stages.
3. **Clinton:** explicit screw-axis and cylinder-intersection model with an ellipse equation.
4. **Verheyen:** symmetry-generated dipolygonids; state the formal definition and the published count, but do not display an unverified list of twenty.
5. **Matsumoto–Segerman:** a modern engineered case where the angle law is nonlinear and acircular gears are constructed numerically.

Do not present all five as one universal mechanism. Present them as five distinct ways to define and constrain a transformation.

## 6. Corrections to the preliminary taxonomy

- The NASA CR-1735 abstract identifies five expandable-structure concepts (telescoping, folding, fan, umbrella, variable geometry); these should not be confused with five Jitterbug variants.
- The evidence that Stuart includes incidence-changing mosaic transformations comes from a secondary-source excerpt and Clinton's historical account. A direct scan transcription remains outstanding.
- The snub-cube claim is not established by the evidence assembled here. Do not say that NASA CR-1735 specifically supplies a snub-cube path. Snub forms occur in broader polyhedral catalogues, but a specific Stuart/Clinton kinematic path needs its own source and constraint verification.
- Verheyen's twenty-type count is established at abstract level; the individual twenty entries remain open.

## 7. Source register

1. H. F. Verheyen, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250, DOI 10.1016/0898-1221(89)90160-0.
2. MaRDI/zbMATH review, including the formal dipolygonid definition: https://portal.mardi4nfdi.de/wiki/The_complete_set_of_Jitterbug_transformers_and_the_analysis_of_their_motion
3. Joseph D. Clinton, *Advanced Structural Geometry Studies, Part II*, NASA CR-1735 (1971), NASA NTRS record: https://ntrs.nasa.gov/citations/19710028061
4. Joseph D. Clinton, “Intersecting Cylinders and the Jitterbug,” *Bridges* (2004), pp. 345–346: https://archive.bridgesmathart.org/2004/bridges2004-345.pdf
5. Duncan R. Stuart, “Polyhedral and Mosaic Transformations,” *The Student Publications of the School of Design* 12(1) (1963), pp. 2–28, NC State Libraries catalogue: https://d.lib.ncsu.edu/collections/catalog/ua110_200-003-cn0027-v12n1
6. Robert E. Williams, *The Geometrical Foundation of Natural Structure: A Source Book of Design*, Dover, 1979, Chapter 6, §6-5, pp. 216–220. Searchable excerpt: https://www.scribd.com/document/486455209/The_Geometrical_Foundation_of_Natural_Structure-a-Source-Book-o-pdf
7. NASA literature index excerpt summarising CR-1735's five expandable-structure concepts: NASA SP-7046, https://ntrs.nasa.gov/api/citations/19790021030/downloads/19790021030.pdf

## Epistemic labels

- **PRIMARY_SOURCE_METADATA:** publication details for NASA CR-1735, Stuart 1963, and Verheyen 1989.
- **PRIMARY_SOURCE_TEXT:** Clinton 2004 double-face construction and ellipse equation; MaRDI formal definition reproducing Verheyen's construction.
- **SECONDARY_SOURCE_RECONSTRUCTION:** Stuart's example transformation chain and connectivity-changing mosaic operation.
- **OPEN:** complete Stuart scan transcription; all twenty Verheyen dipolygonid entries; exact constraint equations for each Stuart transition; a common stratified configuration-space construction.


## 8. Provenance correction added 2026-12-20

The searchable excerpt used for the detailed Stuart transformation sequence and the reconnection example is **Robert E. Williams, _The Geometrical Foundation of Natural Structure: A Source Book of Design_**, Chapter 6, §6-5, pp. 216–220—not Arthur Loeb's _Space Structures_. Williams explicitly cites Stuart (1963) in the footnote to the two-dimensional reconnection example and again attributes the broader polyhedral rotation-translation theory to Stuart.

Accordingly, the earlier wording in §1 that attributed this particular passage to Loeb is withdrawn. The source-grounded transcription is now recorded separately in `research/stuart_1963_source_transcription.md`. It includes the `{6,3} → 3.6.3.6` tessellation reconnection example, the four three-dimensional rotation-translation rules, and the reported octahedron → icosahedron → cuboctahedron → cube sequence. These remain secondary-source transcriptions pending direct inspection of Stuart's 1963 scan.

**Correction status:** the source attribution is corrected; no claim is made that the primary Stuart scan or exact incidence matrices have been recovered. A separate Figure 6-18 stage inventory now records the standard f-vectors and face-size counts, with executable combinatorial checks; it does not claim to reconstruct the figure's face correspondences.
