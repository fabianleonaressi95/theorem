# Unified presentation — scientific deck and speaker notes
## From geometric construction to binocular reconstruction, discrete encoding, and open dynamics

> **Superseded for the 50-minute format (17 Dec 2026):** the timing and
> sequence authority is now note `46` §8 implemented by
> `47_talk_script_50min.md`. This document remains the source draft for
> slide content and the 10-minute Q&A bank.

**Audience:** Baldi and Guadagnuolo  
**Presentation language:** English  
**Timing:** 27 minutes presentation + 10 minutes discussion + 3 minutes closing = 40 minutes  
**Format:** 16 slides. Each slide has on-screen content, spoken notes, visual direction, formula pronunciation, a transition, and a boundary/likely objection.  
**Status:** editorial/scientific synthesis based on the 16 December 2026 audit in `44_presentazione_unificata.md`, the extracted source deck, note 13, note 16, and the two versions of note 27.

---

## Scientific review — decisions applied

This deck does not treat the nine levels as nine independent theories or as a chain of already-proved physical identifications. It uses them as an epistemic map:

1. geometric primitives and metric constructions;
2. bicircular geometry and the Vesica;
3. binocular observation: Vieth–Müller horopter and Panum tolerance;
4. optical reconstruction and triangulation;
5. modal representation: Zernike and finite Hodge matrices;
6. sampling, zone coding, and the Q6 product alphabet;
7. dynamics: the ball as a test problem, not a validated Q6 predictor;
8. higher and parallel structures: C60/A5, Fibonacci–Zeckendorf, sheaf/Hodge, Minkowski–Eisenstein;
9. physical hypotheses: holography/Orch OR and PSU–Anti-Twin.

**Terminology and evidence rules**

- `PROVED` / `EXACT_CERTIFICATE`: exact mathematical statement or reproducible finite certificate, within its stated assumptions.
- `NUMERIC`: result measured on a specified numerical ensemble or grid; not a theorem about all inputs.
- `CONDITIONAL`: valid only under stated assumptions.
- `MODEL TO TEST`: a model formulation without empirical validation.
- `OPEN`: not established by the current work.
- `PHYSICAL HYPOTHESIS`: speculative physical interpretation, not a consequence of the mathematical certificates.

Every bridge must state: **what is preserved, what is lost, and what remains unproved**.

---

# Slide 1 — One world, many observations
**Time:** 1:15

### On screen
**From geometric construction to the reconstruction of space**

Two eyes receive two different projections. We nevertheless experience one scene.

Central question: **How can partial observations be combined into a coherent representation of the world?**

### Visual direction
A restrained image of one scene viewed from two nearby positions. Show two rays converging on one target. Avoid Q6 symbols on the opening slide.

### Speaker notes — say
“When we look at the world, it seems to arrive already assembled. Objects have positions, distances and trajectories. But the information reaching us is not a single, complete picture. Our two eyes occupy different positions and receive different projections. The brain has to reconcile them.

This gives us a concrete scientific question: how can distinct observations support one coherent reconstruction? We will follow that question from geometry to operators, from operators to discrete representations, and finally to the harder question of dynamics.”

**Pause:** let the audience inspect the two rays before introducing any formula.

### Formula pronunciation
No formula on this slide.

### Boundary / likely objection
Do not claim that the mathematical model is a model of the brain. The opening question motivates the investigation; it is not evidence for a biological mechanism.

**Transition:** “Before comparing observations, we need to be precise about the geometry of the objects we construct.”

---

# Slide 2 — Geometry before interpretation
**Time:** 1:30

### On screen
**Points, distances, circles and spheres**

- A point is represented by coordinates once a reference frame is chosen.
- Euclidean distance gives a metric relation.
- A circle and a sphere are loci at fixed distance from a centre.
- Constructibility with ruler and compass is stricter than representability in coordinates.

Show:
[
d(P,Q)=\\sqrt{(\\Delta x)^2+(\\Delta y)^2+(\\Delta z)^2}.
]

### Visual direction
Progress from two points to a segment, a circle, and a sphere. Add a small inset distinguishing “representable” from “constructible”.

### Speaker notes — say
“We begin with elementary geometry, not because the point is a physical building block, but because it gives us a clean language for positions and relations. Coordinates represent points; a metric measures separation. A circle and a sphere are then defined by the same idea in different dimensions.

There is also a useful distinction between a number that can be represented and one that can be constructed with ruler and compass. The square root of three and the golden ratio are constructible; the cube root of two is not. This reminds us that a coordinate description and a geometric construction are different kinds of claims.”

### Formula pronunciation and meaning
Read (d(P,Q)) as: “the distance from P to Q equals the square root of delta x squared plus delta y squared plus delta z squared.” It is the ordinary Euclidean distance in three dimensions.

### Boundary / likely objection
The philosophical language of an “absolute point” is not a theorem of Euclidean geometry. Present (P_0) as a chosen primitive of the construction, not as a physical entity proved to exist before space.

**Transition:** “A particularly useful construction from two circles is the Vesica Piscis.”

---

# Slide 3 — The Vesica: an exact bicircular construction
**Time:** 1:30

### On screen
**Two equal circles, one common chord**

For equal radii (R) and centre separation (d):
[
L=2sqrt{R^2-rac{d^2}{4}}.
]
For (d=R):
[
L=sqrt{3},R.
]

The corresponding intersection of two equal spheres is a circle in the radical plane.

### Visual direction
Show two congruent circles and their lens-shaped overlap. Beside it, show two spheres and their circular intersection. Label the common chord, the intersection circle, and the radical plane separately.

### Speaker notes — say
“The Vesica is an exact construction: the common region of two congruent circles. Its common chord has a length determined by the radius and the distance between the centres. When the centre separation equals the radius, the chord length is square root of three times the radius.

The same calculation extends to two equal spheres. Their surfaces intersect in a circle. The chord in the planar construction and the diameter of the spherical intersection circle are related by the same radius calculation.

This is a genuine geometric correspondence. It is not yet a statement about the eye, the retina, or the shape of binocular perception.”

**Pause:** point to the chord in the planar figure, then to the intersection circle in the spatial figure.

### Formula pronunciation and meaning
“L equals two times the square root of R squared minus d squared over four.” This is the common-chord length.  
“For d equals R, L equals square root of three times R.” This is the special equilateral-triangle case.

### Boundary / likely objection
Do not call the Vesica the geometry of stereopsis. The generic binocular triangle is not a Vesica: for an eccentric target, the two eye-to-target distances need not be equal.

**Transition:** “The binocular problem has its own exact reference geometry: the Vieth–Müller horopter.”

---

# Slide 4 — Vieth–Müller and Panum are not the same thing
**Time:** 2:00

### On screen
**An ideal locus and a tolerance band**

- **Vieth–Müller horopter:** the frontally relevant locus of zero disparity in the specified symmetric geometry.
- **Panum’s fusional area:** a tolerance band around the ideal correspondence, not the zero-disparity locus itself.

In the audited configuration:
[
\\delta=0 \\quad \\text{on the front Vieth–Müller arc}.
]
The numerical Panum band used in the audit is:
[
|\\delta|\\leq 0.02 \\text{rad}.
]

### Visual direction
Draw the two eye centres, fixation point, the front Vieth–Müller circle/arc, and a visibly thicker surrounding Panum band. Label the rear arc as excluded from the relevant front-facing construction. Do not depict the Vesica as either curve.

### Speaker notes — say
“This is the most important correction to the original binocular slides. The ideal zero-disparity locus is not just the fixation point. In the symmetric geometry being audited, it is the front arc of the Vieth–Müller horopter.

Panum’s area is a different object. It describes a tolerance around ideal correspondence: small disparities can still be fused. The horopter is the ideal locus; Panum is the tolerance region.

Therefore the statement ‘disparity grows as we move away from fixation’ is only a local description in this setup. It is not globally correct along the entire front horopter, where the model gives zero disparity.”

**Pause:** ask the audience to identify which line is the ideal locus and which region is the tolerance band.

### Formula pronunciation and meaning
“Delta equals zero on the front Vieth–Müller arc”: the two projections have zero modeled disparity on that locus.  
“Absolute delta is less than or equal to zero point zero two radians”: this is the numerical tolerance threshold used in this audit, not a universal biological constant.

### Boundary / likely objection
The exact zero-disparity statement is tied to the specified geometric construction and front arc. The numerical Panum threshold is an audit parameter and should not be presented as a universal physiological limit. The rear arc is geometrically degenerate for the intended viewing configuration.

**Transition:** “Once two viewing directions are known, the next mathematical operation is triangulation.”

---

# Slide 5 — Two projections, one reconstructed point
**Time:** 1:45

### On screen
**Triangulation and the operator viewpoint**

Two viewing rays plus a known baseline determine a point in the ideal geometric model.

A general operator notation is:
[
widehat E_L=H_LE,qquad widehat E_R=H_RE,
]
[
E_{m rec}=R_Lwidehat E_L+R_Rwidehat E_R.
]

The ideal reconstruction condition is:
[
R_LH_L+R_RH_R=I.
]

### Visual direction
First show two rays intersecting at a target. Then show a simple two-channel operator diagram: source → (H_L,H_R) → reconstruction operators → estimate. Keep the two pictures visually distinct.

### Speaker notes — say
“Triangulation is the clean geometric core. Each eye supplies a direction. The known baseline between the eyes supplies the missing scale. Under the ideal geometric assumptions, the point can be reconstructed from the two directions.

We can also write a more general operator model. Each channel transforms the underlying signal; reconstruction operators combine the two observations. The identity condition says that, in the idealized model, the combined reconstruction recovers the original signal.

This is a useful mathematical target. It is not a claim that the brain literally implements these exact linear operators.”

### Formula pronunciation and meaning
“E hat sub L equals H sub L times E; E hat sub R equals H sub R times E.” These are the two channel observations.  
“E rec equals R sub L E hat sub L plus R sub R E hat sub R.” This is the reconstructed estimate.  
“R sub L H sub L plus R sub R H sub R equals the identity.” This is the ideal exact-reconstruction condition.

### Boundary / likely objection
Exact triangulation in the specified model does not establish a neural implementation. The operator identity is an ideal-observer condition; physiological realization remains a model to test.

**Transition:** “The next issue is that real observations are not retained with unlimited detail.”

---

# Slide 6 — From continuous light to a reduced signal
**Time:** 1:45

### On screen
**Sampling is a choice, and every choice has a kernel**

- Light is a continuous field over wavelength, position, direction and time.
- A three-channel LMS model maps spectral input to three cone responses.
- Different spectra can produce identical LMS responses: metamerism.
- In the audited 81-component construction, the response map has rank 3 and a 78-dimensional null space.

### Visual direction
Show two different spectral curves entering the same three LMS response bars. Beside it, show a dimensional reduction funnel labelled “81 spectral coordinates → 3 responses; 78-dimensional kernel”.

### Speaker notes — say
“Here the central idea becomes information-theoretic. The light field contains far more detail than a compact sensory representation can retain. In the three-channel cone model, distinct spectra can produce the same LMS responses. These are metamers.

In the audited finite construction, the input has 81 spectral coordinates and the response map has rank three. The kernel therefore has dimension 78. This is an exact statement about that linear map.

It does not mean that vision is useless or that all information disappears. It means that after this projection, the original spectrum cannot be uniquely recovered from the three responses alone.”

### Formula pronunciation and meaning
“Dimension of the kernel plus rank of A equals dimension of V.” This is rank–nullity: the input space splits into information that the map detects and directions it loses.

### Boundary / likely objection
The 81-to-3 calculation is a specified finite model, not a complete physiological account of colour vision. Keep information loss distinct from spatial quantization and from failure to find a canonical encoding.

**Transition:** “After the sensory projection, we can choose a basis to describe the remaining signal.”

---

# Slide 7 — Zernike modes and the finite Hodge construction
**Time:** 2:00

### On screen
**Modal representation is exact at one level; transfer is still open**

- Zernike polynomials form a modal basis on a disk.
- No standard radial truncation gives exactly seven modes: counts include 6 for (n\leq2) and 10 for (n\leq3).
- Exact Zernike Gram, Galerkin stiffness and Hodge mass matrices have been certified on the stereographic hemisphere (#1417–#1419).
- Spectral convergence, a compatible finite de Rham complex, transfer to Q6, and real-data validation remain OPEN.

### Visual direction
Show a small set of Zernike modes, then a clean block-matrix illustration labelled Gram / stiffness / Hodge mass. Add a boundary label “finite matrix certificates ≠ validated visual model”.

### Speaker notes — say
“Zernike modes give us a disciplined way to represent functions on a disk. We can compare coefficients between channels and build finite matrices for inner products and differential operators.

There is now a concrete mathematical result: the Gram matrices, Galerkin stiffness matrices and Hodge mass matrices on the stereographic hemisphere have exact certificates. This is a finite-dimensional algebraic achievement.

But we must not overstate it. Seven modes per channel is a modeling choice, not a canonical Zernike truncation. Nor do exact finite matrices establish spectral convergence, a complete compatible finite de Rham complex, a transfer to Q6, or a perceptual result.”

**Pause:** point to “exact matrices” and then to “open transfer”. Make the distinction explicit.

### Formula pronunciation and meaning
If showing the modal expansion, read:
“I of rho and theta equals the sum over n and m of a sub n m times Zernike Z sub n m of rho and theta.”
It says that a signal is represented as a weighted sum of basis modes.

### Boundary / likely objection
Do not say “Zernike proves Hodge structure of vision”. The certificates concern specific finite matrices on a specified domain. Biological interpretation and convergence are separate questions.

**Transition:** “We now have a route from observations to a finite set of zones. The next step is combinatorial.”

---

# Slide 8 — From binocular coordinates to eight zones
**Time:** 1:30

### On screen
**A common coordinate frame before discretization**

- Separate quantization can produce mismatched zones.
- A cyclopean reference defines a common coordinate system.
- The eight-zone map to (\mathbb F_2^3) is an exact finite coding once the zone rule is fixed (#1384).
- The continuous-to-discrete choice is still a modeling decision; it is not a unique canonical law.

### Visual direction
Show left-eye and right-eye fields with inconsistent independent partitions, then a shared cyclopean reference and matched zones. Avoid implying that this partition is the only possible one.

### Speaker notes — say
“To combine two observations, it is not enough to give each eye its own convenient partition. The two partitions must be comparable. A common cyclopean reference gives both channels the same coordinate convention.

Once the eight zones are defined, the mapping of their labels to three binary coordinates is exact. That is a finite coding result. It does not prove that the continuous visual field naturally comes pre-divided into these eight zones. The rule for selecting the zones remains part of the model.”

### Formula pronunciation and meaning
“F two to the third”: the three-dimensional vector space over the two-element field, containing eight binary triples.

### Boundary / likely objection
Do not confuse an exact zone-label encoding with a uniquely determined biological discretization. The encoding is exact after the zone rule has been chosen; the choice itself is not canonical.

**Transition:** “Pairing the two eight-state channels gives the Q6 alphabet.”

---

# Slide 9 — Q6: a 64-state product alphabet
**Time:** 2:00

### On screen
**Two eight-state channels produce 64 paired configurations**

[
Q6=T\times T,qquad |Q6|=8\times8=64.
]

For the tensor-product function space:
[
64=1+7_L+7_R+49.
]

Interpretation of the tensor decomposition:
- one constant/reference component;
- seven left-only components;
- seven right-only components;
- forty-nine mixed components.

### Visual direction
A clear 8×8 grid. Mark the reference cell, first-factor variation, second-factor variation, and the 7×7 mixed block. State “tensor-product decomposition” prominently.

### Speaker notes — say
“Q6 is the Cartesian product of two sets of eight states. It therefore has 64 paired configurations. The useful structure is not just the number 64, but the tensor decomposition into a constant component, two one-factor components and a mixed component.

The mixed block has 49 dimensions. It is not an error term. It is the part of the tensor space that depends jointly on both factors.

We must keep the mathematical statement precise: this is a decomposition of the tensor-product function space under the specified factor structure. It is not automatically a statement about the frequencies of observed events, nor does it mean that every physical system has 64 states.”

### Formula pronunciation and meaning
“Q six equals T cross T; the size of Q six is eight times eight, which is 64.”  
“Sixty-four equals one plus seven left plus seven right plus forty-nine mixed.” This is the dimension count of the tensor-product decomposition.

### Boundary / likely objection
Do not call the four terms observed event counts. The event partition and the orthogonal ANOVA decomposition are distinct constructions. Their labels may look similar, but they answer different questions.

**Transition:** “The distinction becomes essential when we ask what the trajectory data actually occupy.”

---

# Slide 10 — What the trajectory audits do — and do not — show
**Time:** 2:00

### On screen
**Q6 is currently a coding, not a demonstrated predictive dynamics**

- The sampled trajectories visit about 5–7 of the 64 states in the audited setup.
- The observed event partition is dominated by the mixed 49 class; one-eye-only events are rare but can occur.
- Their frequency depends on trajectory, initial conditions and resolution.
- Several audits found no robust predictive gain from the tested Q6 transition encodings.
- **Transition prediction: OPEN.**

### Visual direction
Show a 64-cell grid with only a small subset highlighted, next to a trajectory timeline. Use a separate bar chart for event classes, clearly labelled “this ensemble / numerical result”. Do not draw the bars as universal probabilities.

### Speaker notes — say
“This is where we must be particularly disciplined. The 64 states define the alphabet, but the tested trajectories occupy only a small part of it: roughly five to seven states in the audited setup.

The observed changes are mostly joint changes in the event partition. The one-eye-only sectors are not forbidden; later tests populated them. Their frequency depends on the trajectory and on resolution.

The most important result is negative but useful: the tested extensions have not demonstrated robust predictive improvement. Q6 currently provides a structured encoding of observations. It has not yet been shown to predict the next state reliably.”

**Pause:** allow the audience to distinguish “64 possible labels” from “5–7 visited labels”.

### Formula pronunciation and meaning
If showing the event update, read:
“z at time t plus one equals z at time t XOR d at time t.”
This expresses the exact binary update rule for the chosen zone labels. It does not establish a Markov law.

### Boundary / likely objection
Do not say the mixed 49 sector “causes” the observed motion or that the unpopulated sectors are physically impossible. The evidence is ensemble- and resolution-dependent. Markov order and predictive power remain OPEN.

**Transition:** “The same caution applies when we compare Q6 with other discrete number systems.”

---

# Slide 11 — Fibonacci and Zeckendorf: mappings without a canonical law
**Time:** 1:30

### On screen
**A correspondence is not yet an algebraic equivalence**

- Fibonacci and Zeckendorf representations have exact internal definitions.
- Several maps to the eight Q6 labels have been constructed.
- The maps are non-canonical; the obvious positional map is tautological.
- A group-law-preserving correspondence has not been established.
- A finite automaton compatible with the desired operations remains OPEN.

### Visual direction
Show a short Zeckendorf expansion next to eight labelled Q6 states, separated by a dotted arrow marked “non-canonical encoding”. Do not draw a solid equivalence arrow.

### Speaker notes — say
“The Fibonacci and Zeckendorf systems are mathematically well-defined. We have also built maps from their labels to the Q6 alphabet. But the existence of a map is not the same as a canonical correspondence.

The obvious positional construction merely repackages the labels. Other encodings can be useful, but they do not automatically preserve the relevant group operation. The current work documents that obstruction.

So the right statement is not ‘Fibonacci is Q6’. It is: several encodings exist, none has yet supplied the canonical algebraic compatibility we want.”

### Formula pronunciation and meaning
“F sub n plus two equals F sub n plus one plus F sub n.” This is the Fibonacci recurrence: each term is the sum of the two preceding terms.

### Boundary / likely objection
Do not present the non-canonical maps as a theorem identifying the two structures. The automaton question remains open.

**Transition:** “A different discrete correspondence, involving the icosahedral structure, has a stronger status.”

---

# Slide 12 — C60 and A5: the correspondence has been constructed
**Time:** 1:30

### On screen
**The 60-to-60 correspondence is no longer an open existence claim**

- The truncated icosahedral complex has 60 vertices, 90 edges and 32 faces.
- The rotational symmetry group is (A_5), of order 60.
- PR #1349 constructs an explicit bijection between the 60 vertices and the 60 group elements.
- The conjugacy classes have sizes (1+15+20+12+12); the 24 elements of order five split into two classes of 12.
- Interpretation as a physiological or dynamical model remains OPEN.

### Visual direction
Show the truncated icosahedron and a separate 60-node representation of A5. Connect them with a solid arrow labelled “explicit bijection constructed”; add a dotted arrow labelled “interpretation open”.

### Speaker notes — say
“Here we have a genuine update to the earlier presentation. The correspondence between the 60 vertices and the 60 elements of A5 is no longer merely a proposed numerical coincidence. An explicit bijection has been constructed and the class counts have been checked.

There is also a correction to the symmetry slide: the 24 elements of order five do not form one conjugacy class in A5. They split into two classes of 12.

What remains open is not the existence of the finite correspondence. It is what, if anything, this correspondence means for perception or for the physical dynamics of the ball.”

### Formula pronunciation and meaning
“A five”: the alternating group on five letters, here the rotational symmetry group of the icosahedron, with 60 elements.  
“One plus fifteen plus twenty plus twelve plus twelve equals sixty”: the conjugacy-class size count.

### Boundary / likely objection
A bijection between two 60-element sets does not by itself identify their actions, geometries or physical meanings. State exactly what the certificate constructs and stop there.

**Transition:** “There is another family of structures, Hodge and sheaf operators, which should be shown as mathematical work in progress rather than as a perceptual result.”

---

# Slide 13 — Hodge and sheaves: exact operators, no demonstrated predictive gain
**Time:** 1:30

### On screen
**Operator construction is not the same as model validation**

- Exact finite Zernike Gram, stiffness and Hodge mass matrices: certified.
- In the D6 block calculation, zero curvature for the tested orthogonal degree-zero connection is trivial for that connection class.
- Learned non-orthogonal sheaf maps worsened the benchmark error; constrained variants did not outperform the ordinary graph / orthogonal baseline.
- GazeBaseVR: ingestion and quality-control protocol, not yet a real-data benchmark.
- Transfer to Q6 and predictive or physiological benefit: OPEN.

### Visual direction
Show a discrete complex with vertices, edges and faces, and a small Hodge-Laplacian schematic. Add a red boundary line separating “operator certificates” from “empirical validation”.

### Speaker notes — say
“Hodge theory gives us a language for functions, edge flows and higher-dimensional structure. Sheaf methods allow local data and transports to be attached to a network.

The current work contains exact operator constructions and numerical comparisons. But the benchmark results do not show a predictive advantage for the learned sheaf models. One tested non-orthogonal learned model worsened the error. The zero-curvature statement for the orthogonal degree-zero connection is mathematically correct but does not, by itself, reveal a nontrivial curvature mechanism.

GazeBaseVR is currently an ingestion and quality-control protocol. We do not yet have a real-data validation result.”

### Formula pronunciation and meaning
If displaying the Hodge Laplacian, read:
“Delta equals d times d-star plus d-star times d.”
It combines the differential and its metric adjoint on the relevant degree.

### Boundary / likely objection
Do not claim a sheaf-neural-network improvement, a biological validation, or a general Weitzenböck theorem from the flat special case. Keep exact algebra, benchmark evidence and real-data validation separate.

**Transition:** “A separate algebraic-geometric result concerns the cyclotomic field Q of a fifteenth root of unity.”

---

# Slide 14 — Minkowski–Eisenstein: a parallel algebraic branch
**Time:** 1:15

### On screen
**A certified cyclotomic lattice, not a bridge to Q6**

[
K=\mathbb Q(\zeta_{15}),\qquad [K:\mathbb Q]=8.
]

- The four complex embeddings give a representation in (\mathbb C^4).
- The discriminant is (1,265,625=3^4\cdot5^6).
- The certified Minkowski covolume is (70.3125).
- No cut-and-project window, physical-space projection, or map to Q6 has been established.

### Visual direction
Show a cyclotomic lattice / four complex embedding diagram, separate from the Q6 8×8 grid. Use a side branch rather than an arrow into Q6.

### Speaker notes — say
“This is a mathematically interesting but separate branch. The cyclotomic field generated by a fifteenth root of unity contains the order-three and order-five roots in a common higher-dimensional setting. Its Minkowski embedding gives a lattice in four complex dimensions, and the discriminant and covolume have exact certificates.

But this does not yet produce a Penrose tiling, a cut-and-project construction, or a map to the 64 Q6 states. The correct presentation is a parallel geometric-algebraic programme, not a missing link in the binocular chain.”

### Formula pronunciation and meaning
“Q of zeta fifteen, with degree eight over Q.” The field has degree eight over the rationals.  
“The covolume is seventy point three one two five.” This is the certified lattice volume in the stated Minkowski embedding.

### Boundary / likely objection
Do not claim a quasicrystal construction or Q6 compatibility. Those are future steps, not current results.

**Transition:** “The most demanding extension is no longer static representation. It is time evolution.”

---

# Slide 15 — The ball: a first dynamic test, not a completed theory
**Time:** 2:00

### On screen
**From a sequence of configurations to a law of motion**

A standard model:
[
m\ddot r=mg+F_D+F_M,
]
[
F_D=-\tfrac12 C_D\rho A|v|v,qquad
F_M=k(\omega\times v).
]

- Gravity, drag and Magnus force define a standard dynamical model.
- The impulse relation (Delta p=\int F\,dt) is established.
- The Magnus coefficient and contact model require calibration.
- The tested Q6 encoding has not demonstrated robust transition prediction.

### Visual direction
Show a ball trajectory with gravity, drag and Magnus arrows. Below it, show sampled frames mapped to Q6 labels. Make the physical trajectory and its discrete encoding visually separate.

### Speaker notes — say
“The ball is useful because it turns the abstract question into a measurable one. Its motion is influenced by gravity, aerodynamic drag and, when it spins, the Magnus force. These are standard ingredients of a dynamical model.

The impulse relation connects force over time to the change in momentum. That part is established. But parameters such as the effective Magnus coefficient need calibration, and the contact model is a simplification.

The Q6 question is different: can the sequence of observations be encoded in Q6 in a way that predicts the next configuration? The audits so far have not demonstrated that. We can distinguish sampled trajectories, but a robust predictive law remains open.

So the ball is the first dynamic test of the representation, not evidence that Q6 already describes physical dynamics.”

**Pause:** contrast the continuous trajectory with the discrete labels below it.

### Formula pronunciation and meaning
“m r double dot equals m g plus F sub D plus F sub M.” Mass times acceleration equals gravitational force plus drag plus Magnus force.  
“F sub D equals minus one half C sub D rho A absolute v times v.” This is the quadratic drag model.  
“F sub M equals k times omega cross v.” This is a Magnus-force model, with a coefficient that must be specified or measured.  
“Delta p equals the integral of F with respect to time.” This is impulse–momentum.

### Boundary / likely objection
Do not say that the observed Q6 labels predict the ball’s trajectory. The current evidence supports a descriptive encoding; predictive performance is OPEN. Do not present the ball model as an experimentally calibrated result unless the relevant calibration data are added.

**Transition:** “We can now put the entire programme on one map and see which arrows are solid and which are still questions.”

---

# Slide 16 — One architecture, different evidence levels
**Time:** 2:00

### On screen
**A map of results, not a claim that everything is already unified**

**Main reconstruction chain**
Geometry → Vieth–Müller → triangulation/operators → modal representation → sampling → Q6 encoding → dynamic test.

**Parallel mathematical branches**
- Vesica / Eisenstein geometry;
- Fibonacci / Zeckendorf encodings;
- C60 / A5 symmetry;
- Hodge / sheaf operators.

**Physical hypotheses**
- holography / Orch OR;
- PSU–Anti-Twin.

Bottom line:
**Preserve what is certified. Label what is numerical. Keep open questions open.**

### Visual direction
Use a central horizontal chain with solid arrows only for established constructions and carefully labelled modeling transitions. Place the parallel branches above or below as separate lanes. Put the physical hypotheses in a clearly separated final lane. No single arrow should imply that a parallel branch has already been identified with Q6.

### Speaker notes — say
“We can now summarize the architecture without pretending that every connection has the same status.

The main chain begins with geometry, passes through the exact binocular reference construction, triangulation, modal representation and sampling, and reaches Q6 as a finite encoding. The move from that encoding to a predictive dynamical law is still an open research question.

Other results sit alongside this chain. The Vesica and the cyclotomic lattice are geometric-algebraic branches. Fibonacci and Zeckendorf provide non-canonical encodings. C60 and A5 have an explicit finite correspondence, while its interpretation remains open. Hodge and sheaf methods provide operator constructions, but no demonstrated predictive or physiological advantage.

Finally, holography, Orch OR and PSU–Anti-Twin are physical hypotheses. They may motivate future tests, but they are not consequences of the finite geometric certificates.

The unifying principle is therefore methodological: at every transformation, state what is preserved, what is lost, and what remains unproved. That is a stronger and more useful claim than saying that all these structures are already one theory.”

### Formula pronunciation and meaning
No new formula. If the audience asks for the central Q6 count, repeat: “sixty-four equals one plus seven left plus seven right plus forty-nine mixed,” and clarify that it is the tensor-space dimension count.

### Boundary / likely objection
Do not label the full architecture a proved physical unification. It is a research architecture with exact sub-results, numerical findings, conditional models and explicit open bridges.

**Transition to discussion:** “The question I would like to leave open is not whether the labels can be made to fit, but which invariants survive the passage from continuous observations to discrete states and then through time.”

---

## Closing — 3 minutes (after discussion)

### Final spoken statement
“The strongest result of this programme is not that one discrete structure explains everything. It is that we can now make the transitions explicit and audit them. We know where the geometry is exact, where the operators have finite certificates, where the numerical evidence is limited, and where the proposed physical interpretation remains open.

The next scientific milestone is therefore precise: test whether a better-specified sampling and state representation can predict transitions on independent trajectories and, separately, on real binocular data. Until that succeeds, Q6 is a structured encoding—not a validated law of visual or physical dynamics.”

### Three final questions to leave on screen
1. Which information should a discretization preserve?
2. Which operator or invariant can certify that preservation?
3. Can the representation predict transitions on independent data?

---

## Ten-minute discussion — anticipated objections and concise answers

### “Is the Vesica the same as the Vieth–Müller horopter?”
No. The Vesica is the common region of two congruent circles (or spheres). The Vieth–Müller horopter is a locus of zero binocular disparity in a specified viewing geometry. They are distinct constructions.

### “Does the 0.02-radian Panum threshold hold universally?”
No. It is the numerical tolerance used in the cited audit. Physiological fusion limits depend on conditions and must not be reduced to a universal constant by this calculation.

### “If Q6 has 64 states, why do trajectories visit only five to seven?”
The alphabet size and empirical coverage are different quantities. The tested trajectories and discretization visit only a small subset. This is a statement about the audited ensemble, not a theorem that the other states are impossible.

### “Does 64 = 1 + 7 + 7 + 49 prove the observed event frequencies?”
No. It is an exact tensor-product dimension decomposition. The partition of observed changes into unchanged, left-only, right-only and mixed events is a separate empirical classification.

### “Has Q6 been shown to predict motion?”
No. Several tested encodings have not demonstrated robust predictive gain. Prediction remains OPEN.

### “Is the C60–A5 correspondence still conjectural?”
Its explicit finite bijection has been constructed. What remains open is its interpretation as a physiological or dynamical model.

### “Does the cyclotomic lattice generate Q6?”
No. The cyclotomic field and its Minkowski covolume are certified, but no map to Q6 or cut-and-project construction has been established.

### “Does Hodge or sheaf learning improve the eye model?”
No such advantage has been demonstrated. Exact operator construction, benchmark performance and real-data validation are separate stages. GazeBaseVR is currently a protocol, not a completed real-data benchmark.

### “Are PSU–Anti-Twin and Orch OR consequences of the mathematics?”
No. They are physical hypotheses and should remain labelled as such.

---

## Editorial checklist before exporting slides

- [ ] Replace the original slide claiming that disparity is zero only at fixation with the Vieth–Müller horopter slide.
- [ ] Draw Panum as a tolerance band, not as the horopter.
- [ ] Never depict the Vesica and the horopter as the same object.
- [ ] Remove “60 vertices ↔ A5 not yet demonstrated”; replace with “explicit bijection constructed; interpretation open”.
- [ ] Replace “Fibonacci–Q6 to be formalized” with “non-canonical encodings exist; group-compatible canonical map open”.
- [ ] Label (64=1+7+7+49) as the tensor-product decomposition; separately label event statistics as empirical.
- [ ] State that Q6 is an encoding and that transition prediction remains OPEN.
- [ ] Present Zernike–Hodge as exact finite matrices; keep spectral convergence, Q6 transfer and real-data validation OPEN.
- [ ] Present sheaf results without claiming predictive improvement.
- [ ] Place Minkowski–Eisenstein and Fibonacci–Zeckendorf in parallel lanes.
- [ ] Keep PSU–Anti-Twin, holography and Orch OR in the physical-hypothesis lane.
- [ ] Put formula pronunciations and meanings in speaker notes, not as dense slide text.
- [ ] Keep the timing at 27 minutes of exposition, 10 minutes of discussion and 3 minutes of closing.

## Source and provenance map

- Cross-PR audit and claim-by-claim status: `44_presentazione_unificata.md` (PR #1422).
- Original deck text: `testo_estratto.txt`.
- Vieth–Müller architecture and exact bridge audit: `13_architettura_vieth_muller.md`.
- Cyclotomic/Minkowski certificate and explicit non-claims: `16_zeta15_minkowski.md`.
- Earlier unifying principle: `27_narrazione_unificante.md`.
- Sequential audience-facing narrative: `27_narrazione_unificante_discreto_percezione_informazione_dinamica.md`.
- Relevant result branches: PRs #1349, #1384–#1404, #1406–#1419.

**Review status:** this document is a presentation-ready scientific script and slide specification. It does not claim that the PowerPoint/PDF export or independent empirical validations have been completed.
