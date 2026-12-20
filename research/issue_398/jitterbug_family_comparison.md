# Jitterbug families relevant to the Vesica–Q6 bridge

Status: RESEARCH MAP, not a proof that these mechanisms are equivalent.

## Why broaden beyond the Gray–Stachel branch

The current T142/T101 bridge uses one particular eight-panel contact cube and one sampled Gray pseudo-arclength path. A failed calibration test does not imply that the Vesica phases cannot couple to a different Jitterbug-like mechanism. It only says that the present finite, unsynchronised data do not identify an unrestricted continuous calibration.

The useful next question is therefore comparative: which mechanism has a state space and incidence structure naturally compatible with six Vesica sectors, eight panel labels, or the 3+1 exceptional Q6 partition?

## Families to distinguish

### J0 — Fuller / Gray classical Vector Equilibrium Jitterbug

- Twelve moving vertices, eight rigid equilateral triangular faces, twelve point hinges in the standard stick-and-connector model.
- The eight triangles move radially and rotate around four 3-fold axes; the VE/cuboctahedral configuration contracts through an icosahedral configuration to the octahedral configuration.
- Gray's single-triangle description places its vertices on a cylinder; four fixed cylinders organize the eight panels in opposite pairs.
- This is the branch currently used by the T142 frame-transport audit.

Primary computational description: Robert W. Gray, *The Jitterbug Motion* (2002), https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf.
Related exposition: https://rwgrayprojects.com/OswegoOct2001/Presentation/prsentationWeb3.html.

### J1 — Verheyen dipolygonid / generalized Jitterbug transformers

Hugo Verheyen's work treats a complete set of Jitterbug-like transformers, called dipolygonids, rather than only Fuller's familiar VE-to-octahedron motion. This is the most promising mathematical umbrella for searching alternate panel counts, incidence graphs, and symmetry types.

Reference: H. Verheyen, “The complete set of jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17 (1989), 203–250. Bibliographic pointer and summary: https://www.orchidpalms.com/polyhedra/uniform/twisters/twisters.htm.

Caution: the repository should not call every polyhedral deformation a Verheyen dipolygonid until its defining combinatorial and kinematic conditions are checked against the paper.

### J2 — Fuller extended transformations and interpenetrating branches

Gray's account also describes continuations beyond the simple octahedral endpoint when panel interpenetration is allowed: two intersecting tetrahedra/cube configurations and further icosahedral stages. These are not the same embedded, non-self-intersecting branch as the classical eight-panel path.

Reference: Gray, “Jitterbug Defines Polyhedra,” https://rwgrayprojects.com/OswegoOct2001/Presentation/prsentationWeb3.html.

Potential relevance: antipodal exchange and branch switching may be more natural here than on a single monotone contraction parameter.

### J3 — Geared Jitterbugs

Elisabetta A. Matsumoto and Henry Segerman, “Geared Jitterbugs,” *Bridges 2019*, https://t.archive.bridgesmathart.org/2019/bridges2019-399.pdf.

This work studies geared versions of Fuller's mechanism and a related cuboctahedral mechanism. The gears impose relations among panel rotations; in the cuboctahedral case, non-circular gears are needed because the rotation rates vary with angle.

Potential relevance: a gear constraint can reduce the mechanism's unconstrained degrees of freedom and may provide the missing low-dimensional calibration class. It is a different constraint model, not merely a reparameterization of Gray's path.

### J4 — Stuart screw-axis / cylinder-intersection transformations

Joseph D. Clinton, “Intersecting Cylinders and the Jitterbug,” *Bridges 2004*, https://archive.bridgesmathart.org/2004/bridges2004-345.pdf.

The paper presents transformations among regular and semiregular polyhedra using screw-axis motion, with vertex trajectories on intersections of cylinders. Its introduction attributes extensions of the Jitterbug concept to Duncan Stuart, including face-, edge-, and vertex-connected transformations.

Potential relevance: cylinder phases and screw angles offer a more direct candidate for comparison with Vesica circle phases than a single Gray pseudo-arclength parameter.

### J5 — Antiprism computational Jitterbug cycles

The Antiprism `jitterbug` tool explicitly distinguishes:
- full-rotation cycles;
- alternating left/right octahedron stages;
- rolling between left/right octahedron stages;
- alternating left/right icosahedron stages;
- face selection and lattice-size variants.

Reference: https://www.antiprism.com/programs/jitterbug.html.

Potential relevance: left/right branch labels give a concrete place to test the user's two-channel / Anti-Twin structure. These software cycle modes are construction options; they are not by themselves a proof of a mechanically realizable continuous linkage.

### J6 — Gray–Stachel extended Jessen branch

This is the branch already present in the repository: eight equilateral panels with a Q3 hinge/contact graph, extended through a family including the Jessen orthogonal icosahedron. Stachel's parameter (t) controls the placement of vertices and panel-frame transport.

Reference: H. Stachel, “The HEUREKA-Polyhedron” (1991), https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf.

Keep it separate from J0: it supplies a mathematically explicit extended branch, but the parameter (t), Gray pseudo-arclength (s), hinge angles, and physical time are not interchangeable without a derived calibration.

## Golden-ratio cosine and the Jessen landmark

The Gray–Stachel/Coxeter–Stott branch has two different kinds of distinguished parameter values, which must be shown separately in any synthesis:

- **Regular-icosahedral golden landmarks:** for \(\Phi=(1+\sqrt5)/2\), the complementary parameters \(t=\Phi^{-1}\) and \(t=\Phi^{-2}\) both have Coxeter–Stott shape ratio \(\Phi\). With
  \[
  \ell(t)^2=3t^2-3t+1,\qquad
  \cos\tau(t)=\frac{2-3t}{2\ell(t)},
  \]
  the exact values are
  \[
  \cos^2\tau(\Phi^{-1})=\frac{7-3\sqrt5}{16},\qquad
  \cos^2\tau(\Phi^{-2})=\frac58.
  \]
  Both cosines are positive on this branch. The two values are not equal: the complementary parameters share the golden shape ratio but not the same transformation angle.
- **Jessen landmarks:** the Coxeter–Stott vertex realization is at \(t=1/3\), with the reflected orientation at \(t=2/3\). Here \(\tau=\pi/6\) and \(\tau=\pi/2\), respectively; the shape ratio is \(2\), not \(\Phi\).
- **Jessen dihedral:** the orthogonal Jessen icosahedron has right/reflex interior dihedrals (90°/270°), so their cosine is zero. This dihedral quantity is not the transformation cosine \(\cos\tau(t)\).

The exact algebraic substitutions are independently tested in tests/test_jessen_golden_cosine.py and documented in research/issue_398/jessen_golden_cosine_audit.md. This separation prevents the golden-ratio signature of the regular-icosahedral landmarks from being misattributed to the Jessen dihedral angle.

### A common shape-ratio coordinate for the golden and Jessen points

The Coxeter–Stott shape ratio
\[
\rho=\frac{\max(t,1-t)}{\min(t,1-t)}
\]
puts the regular-icosahedral and Jessen landmarks on one axis. Its two parameter branches are
\[
t_{\rm low}=\frac1{1+\rho},\qquad t_{\rm high}=\frac{\rho}{1+\rho}.
\]
The transformation cosines are
\[
\cos\tau_{\rm low}(\rho)=\frac{2\rho-1}{2\sqrt{\rho^2-\rho+1}},
\qquad
\cos\tau_{\rm high}(\rho)=\frac{2-\rho}{2\sqrt{\rho^2-\rho+1}}.
\]
At \(\rho=\Phi\) these give the two golden regular-icosahedral parameters; at \(\rho=2\) they give \(t=1/3,2/3\), the two Jessen vertex parameters. Hence the golden and Jessen landmarks are linked by the same shape-ratio coordinate, but remain distinct angle values and distinct geometric configurations. The identities and exact endpoint checks are in research/issue_398/jessen_golden_cosine_audit.md and tests/test_jessen_golden_cosine.py.

## First comparison table

| Family | Moving units / constraint | Natural state data | Candidate Vesica link |
|---|---|---|---|
| J0 Fuller/Gray | 8 rigid triangles; 4 axes; cylinder trajectories | panel rotations, radial coordinate | four cylinder phase pairs; antipodal panel pairing |
| J1 Verheyen | generalized dipolygonid transformers | incidence type, symmetry, mechanism parameters | search for 6-cycle or 6-sector-compatible members |
| J2 interpenetrating | panel crossing and branch continuation | branch/sign data, intersection events | left/right and Anti-Twin branch exchange |
| J3 geared | rigid panels plus gear constraints | gear ratio law, angular coordinates | constrained low-dimensional phase calibration |
| J4 screw/cylinder | screw-axis and cylinder-intersection trajectories | screw angle, cylinder phases | closest direct comparison with Vesica circle phases |
| J5 antiprism cycles | discrete cycle modes and lattice variants | stage, handedness, lattice index | test six-stage and left/right cyclic labels |
| J6 Gray–Stachel | 8 panels, Q3 contact graph, Jessen extension | (t), (	au(t)), frame rotations | current T101/T142 bridge |

## Proposed repository audit

Do not force a 6-to-8 bijection. For each candidate mechanism, record:

1. moving rigid bodies and hinge/gear/strut constraints;
2. configuration-space dimension after removing global Euclidean motions;
3. contact/incidence graph and its automorphism group;
4. antipodal or left/right involution, if it exists;
5. branch points, self-intersections, and singular configurations;
6. exact landmarks (VE, icosahedron, Jessen, octahedron, tetrahedron, etc.);
7. whether its natural angular/cylindrical observables include the Vesica phases;
8. whether synchronized observations can identify a low-dimensional calibration.

The first candidates to implement are J0 and J4 (cylinder/screw coordinates), then J3 (gear constraints), because these expose explicit angular variables. J1 is the broader classification target; J2/J5 are useful for branch and antipodal tests.

## Epistemic boundary

- EXACT_COMBINATORIAL: T101 eight-trigram/sign-triple bijection and T142 induced six-cycle, as audited elsewhere.
- NUMERIC: current Gray panel-frame continuation.
- LITERATURE-SUPPORTED: existence of distinct Jitterbug-like families and geared/screw-axis variants cited above.
- OPEN: which family, if any, admits an incidence-preserving Vesica-to-mechanism map.
- OPEN: a physically calibrated phase-to-configuration law.
- NOT CLAIMED: that the Vesica phases already determine any Jitterbug parameter, or that all listed constructions are mechanically equivalent.
