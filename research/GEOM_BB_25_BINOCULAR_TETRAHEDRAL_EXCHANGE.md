# GEOM-BB-25 — Binocular frame, oriented tetrahedral completion, and eye-exchange class

## 1. Scope and prior-work constraints

This dossier continues GEOM-BB-19, GEOM-BB-22, GEOM-BB-23 and GEOM-BB-24. The earlier binocular model uses the eye baseline, a fixation point, the Vieth–Müller construction and the Vesica, while the algebraic dossiers use a Pascal-derived S3 and the T306 sign-twisted standard S4 representation.

The question is not whether one can place a tetrahedron in a binocular frame (one can), but whether the eye-exchange involution canonically induces a transposition in S4 and whether that is the same S4 action used in T306.

## 2. Oriented binocular frame

Choose two corresponding ocular reference points O_L,O_R (for a symmetric reduced-eye model these may be the rotation centres; for optical projection they may instead be nodal points, but the choice must be stated). Let
C=(O_L+O_R)/2,
b=O_R-O_L,
d=F-C,
where F is the fixation point.

Assume b != 0 and d is not parallel to b. Define
e_1=b/|b|,
d_perp=d-(d.e_1)e_1,
e_2=d_perp/|d_perp|,
e_3=e_1 x e_2.

Then (e_1,e_2,e_3) is a positively oriented orthonormal frame. It is determined by the ordered ocular pair and fixation point; it degenerates when fixation lies on the baseline. This is a geometric frame, not yet a tetrahedral structure.

## 3. A regular tetrahedral direction set (with a residual binary choice)

In frame coordinates define four unit directions
v_1=(1,1,1)/sqrt(3),
v_2=(1,-1,-1)/sqrt(3),
v_3=(-1,1,-1)/sqrt(3),
v_4=(-1,-1,1)/sqrt(3).

They satisfy v_i.v_i=1 and v_i.v_j=-1/3 for i!=j, so they are the vertices of a regular tetrahedron centred at C (after choosing any common radius r>0, take C+r E v_i, with E=[e_1 e_2 e_3]). The frame determines the eight cube directions and splits them into two dual regular tetrahedra, distinguished by the sign of x_1 x_2 x_3. The displayed four are the product-positive choice; the product-negative four form the dual tetrahedron. The frame alone does not select between these two sets, so a residual Z2 choice is required. The scale r is also not fixed by binocular geometry. These four directions are a mathematical completion, not four anatomical or retinal points.

## 4. Eye exchange: exact induced permutation

Exchange the eyes: O_L <-> O_R. Then C and d are unchanged, b changes to -b, and
e_1 -> -e_1, e_2 -> e_2, e_3 -> -e_3.
Thus the frame-coordinate transformation is
Q=diag(-1,1,-1), det(Q)=+1, Q^2=I.

Applying Q to the four tetrahedral directions gives
Qv_1=v_3, Qv_2=v_4, Qv_3=v_1, Qv_4=v_2.
Therefore the induced permutation of the four vertices is
(1 3)(2 4),
a **double transposition**, not a transposition. It is even and belongs to A4, as required for a proper rotational symmetry of an actual regular tetrahedron.

This conclusion is invariant under relabelling: conjugation in S4 preserves cycle type, so a double transposition cannot become a single transposition.

## 5. Important correction: actual tetrahedral symmetry versus the T306 sign twist

The ordinary action of S4 on the centred tetrahedron's three-dimensional standard module is the full tetrahedral symmetry representation in O(3). Its orientation-preserving subgroup is A4, not S4. In particular, a single transposition is orientation-reversing and cannot be a proper rotation of the tetrahedron.

T306 instead uses the sign-twisted standard representation
rho(sigma)=sgn(sigma) Std(sigma),
which has determinant +1 for every sigma in S4. This is a valid homomorphism S4 -> SO(3), but it is **not** the ordinary action of S4 on the four vertices of a regular tetrahedron. For odd sigma it includes an additional central inversion on the standard 3-space. Its image is the octahedral rotation group (isomorphic to S4), rather than the tetrahedral rotation group A4.

Consequently:
- GEOM-BB-24 remains a valid explicit intertwiner between the Pascal S3 representation and the restriction of the T306 sign-twisted S4 representation.
- It does not identify that S4 with the full vertex-permutation symmetry of the binocularly constructed tetrahedron.
- The geometrically induced eye swap in the oriented tetrahedral completion is the even element (13)(24).
- Identifying eye swap with a single transposition in the T306 abstract S4 would require a different, explicitly justified encoding; it does not follow from the natural binocular frame.

This resolves a potential category error between an abstract S4 proper-rotation representation and the actual proper symmetry group A4 of a tetrahedron. Moreover, in the actual tetrahedral rotation group A4, the stabilizer of one vertex is C3, not S3. Thus the S3 subgroup fixing a fourth label in the full abstract S4 cannot be interpreted as the proper rotational stabilizer of a tetrahedral vertex.

## 6. Relation to Vieth–Müller and Vesica

In the symmetric planar model take
O_L=(-b/2,0), O_R=(b/2,0), F=(0,D), with b,D>0. The Vieth–Müller circle passes through O_L,O_R,F. Its centre lies on the perpendicular bisector at
c_VM=(0,(D^2-b^2/4)/(2D)),
and its radius is
R_VM=(D^2+b^2/4)/(2D).

The eye-to-fixation distance is
s=|F-O_L|=|F-O_R|=sqrt(D^2+b^2/4).
The classical Vesica condition s=b is equivalent to D=sqrt(3)b/2. This is a special metric relation in the visual plane; it does not select a fourth tetrahedral vertex or determine the tetrahedron's scale.

The Vieth–Müller circle, the geometric horopter and Panum's fusional area remain distinct notions. In anatomical/asymmetric-eye models, rotation centres, nodal points and optical axes need not coincide; the chosen O_L,O_R must therefore be part of the model data.

## 7. Exact certificate

The audit uses integer coordinates before the common factor 1/sqrt(3). It verifies:
- all four tetrahedral vectors have squared norm 3;
- every distinct pair has dot product -1;
- Q is orthogonal, has determinant +1, and is an involution;
- Q acts on the four vertices by exactly (1 3)(2 4);
- this permutation is even and has order two;
- no relabelling can turn it into a transposition, since cycle type is conjugacy-invariant.

This is an exact finite certificate for the chosen canonical frame construction. It does not prove a biological neural implementation.

## 8. Consequences for the Pascal S3 / T306 bridge

The Pascal S3 from GEOM-BB-22 and the sign-twisted T306 S3 from GEOM-BB-24 are still explicitly equivalent by the rational orthogonal intertwiner O. However, the binocular eye-swap involution just constructed is not a transposition in the four-vertex permutation action. It is a double transposition in A4.

The next representation-theoretic task is to specify an explicit homomorphism from the binocular exchange group C2 into the chosen Pascal S3/T306 model and test whether it is conjugate to the particular element already used in GEOM-BB-22/23. No identification is assumed here.

## 9. Epistemic status

- **PROVED:** the ordered baseline, fixation direction and oriented normal define the frame whenever nondegenerate.
- **PROVED:** either frame-based sign-parity tetrahedral set is regular and eye exchange acts by Q=diag(-1,1,-1) on the chosen set.
- **EXACT_CERTIFICATE:** the induced vertex permutation is (13)(24), a double transposition.
- **PROVED:** ordinary proper rotational symmetries of a regular tetrahedron correspond to A4; a single vertex transposition is not a proper tetrahedral rotation.
- **PROVED:** the T306 sign-twisted S4 action is a different SO(3) representation and must not be identified with the ordinary tetrahedral vertex action.
- **CONDITIONAL:** choosing one of the two dual tetrahedra (a residual Z2 datum); their common scale and physiological interpretation are not fixed.
- **OPEN:** canonical identification with the specific Pascal S3 subgroup; a binocularly derived T306 cocycle; Fano/Singer compatibility; CSS-code preservation; BBGN torsion coupling.

## 10. References

1. J. Turski, “On binocular vision: The geometric horopter and Cyclopean eye,” *Vision Research* 119 (2016), 73–81. DOI: 10.1016/j.visres.2015.11.001. Derives the Vieth–Müller isovergence circle and distinguishes it from the family of geometric horopters.
2. M. Hansard and R. Horaud, “Cyclopean geometry of binocular vision,” *Journal of the Optical Society of America A* 25(9) (2008), 2357–2369. DOI: 10.1364/JOSAA.25.002357. Develops cyclopean coordinates and binocular epipolar geometry.
3. J. Turski, “New results in stereopsis and Listing’s law,” *Scientific Reports* 14 (2024), 22474. DOI: 10.1038/s41598-024-72239-9. Treats asymmetric-eye geometry, iso-disparity conics and torsional orientation.
4. Standard finite-group geometry: the rotational symmetry group of a regular tetrahedron is A4; its full symmetry group including orientation-reversing transformations is S4. The distinction is essential here.

No claim is made that the cited vision literature derives a Fano plane, Q6, Majorana representation or the proposed binocular tetrahedral completion.


## 11. Residual Z2 choice (explicit clarification)

The orthonormal binocular frame canonically gives the eight cube directions (±1,±1,±1)/sqrt(3), not a unique tetrahedron. They split into two dual regular tetrahedra according to sign(x_1 x_2 x_3)=+1 or -1. GEOM-BB-25 audits the product-positive choice; the eye-exchange matrix preserves either parity class and induces a double transposition on either. Selecting which tetrahedron represents the binocular completion requires an additional binary orientation/chirality datum, which is not supplied by baseline, fixation and normal alone.
