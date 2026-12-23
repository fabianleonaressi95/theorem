# T314 — PSU, Kabai geometry, and the quaternionic spin lift

**Status:** EXACT_ARITHMETIC for the generalized-holographic counting identities as stated by the source; EXACT_CERTIFICATE for the finite quaternion group construction below; PHYSICAL_INTERPRETATION_OPEN; PSU–Q6 identification OPEN.

## 1. Research question

Can the Planck Spherical Unit (PSU) counting model, Kabai's tetrahedral circle construction, the octahedral rotation group, and Q6 be joined by structure-preserving maps?

T314 separates four mathematical objects that must not be conflated:

1. Haramein's generalized-holographic count of surface and volume PSU units.
2. Kabai's four tetrahedral plane normals, with the antipodal completion still conditional on the complete notebook.
3. The octahedral rotation group and its binary quaternionic lift.
4. Q6, the six-dimensional Boolean cube with 64 states.

The shared number 64 is a research clue, not an identification.

## 2. Source model: generalized holographic ratio

The ISF article *The Generalized Holographic Model, Part II: Quantum Gravity and the Holographic Mass Solution* (Dr. Inés Urdaneta, presenting Nassim Haramein's model) defines the PSU radius as

    r_l = l/2

and counts surface and volume information for a spherical system of radius r by

    eta = A/(pi r_l^2) = 4 r^2/r_l^2
    R   = V/((4/3) pi r_l^3) = r^3/r_l^3
    Phi = eta/R = 4 r_l/r.

At the model's Planck-mass Schwarzschild radius r = 2l = 4r_l:

    eta = 4 * 4^2 = 64
    R   = 4^3       = 64
    Phi = 1.

These equalities are exact consequences of the stated definitions. They do **not** by themselves prove:
- that 64 non-overlapping spherical voxels exactly tile the volume;
- that 64 equatorial disks exactly tile the surface;
- that the proposed PSU is a physically established microscopic degree of freedom;
- that the generalized-holographic mass formula is an experimentally validated theory of quantum gravity.

The counting formula is a density/normalization prescription. The packing and physical interpretation require independent evidence.

The article additionally states that the result supports a 64-tetrahedron grid representation of space and shows an illustration associated with that grid. The algebra above establishes the two counts eta=R=64; it does not construct 64 tetrahedra, specify their incidence relations, or prove that this particular tetrahedral grid follows from the PSU count. T314 therefore records the 64-tetrahedron-grid statement as a separate source claim whose geometric certificate is OPEN.

The article also associates this radius with the Schwarzschild radius of a Planck mass. Under the conventional Planck mass definition, r_s = 2 G m_P/c^2 = 2 l_P. This algebraic relation is standard; it does not validate the additional PSU interpretation.

## 3. Exact relation to Q6: cardinality only

Q6 is the Boolean group

    Q6_states = (Z/2Z)^6
    |Q6_states| = 2^6 = 64.

The source model yields eta=R=64 at r=2l. Thus there is a numerical equality:

    eta = R = |Q6_states| = 64.

No canonical map is supplied by either construction. In particular:
- surface information units and volume information units are different counted populations;
- Q6 states are six-bit labels with a specified combinatorial adjacency;
- a bijection of 64-element sets would not automatically preserve adjacency, geometry, entropy, or dynamics.

A valid future identification must specify a map and prove the relevant invariants. Until then, label this **CARDINALITY_MATCH / STRUCTURAL_MAP_OPEN**, not an equivalence.

## 4. Kabai tetrahedral frame and octahedral symmetry

From the supplied Mathematica excerpt audited in T313, the four exact unit normals are

    n1 = (0, sqrt(2/3), 1/sqrt(3))
    n2 = (0,-sqrt(2/3), 1/sqrt(3))
    n3 = (sqrt(2/3), 0,-1/sqrt(3))
    n4 = (-sqrt(2/3),0,-1/sqrt(3)).

They satisfy

    |ni|^2 = 1
    ni . nj = -1/3  for i != j.

They are the vertices of a regular tetrahedron on the unit sphere. Their antipodal set {-n1,...,-n4} completes the eight directions of a cube / stella octangula vertex frame. The actual eight-circle Kabai completion remains conditional: T313's supplied code fragment explicitly contains four torus objects, and the complete notebook has not yet been extracted.

The proper rotational symmetry group of the cube/octahedron is the octahedral group O, isomorphic to S4, of order 24. Its action is the rotational symmetry of the stella octangula as a compound of the two dual tetrahedral orientations.

## 5. Quaternionic lift: the binary octahedral group

Unit quaternions form SU(2), and conjugation on pure imaginary quaternions gives the double covering

    SU(2) -> SO(3),   q : v |-> q v q^{-1},

with kernel {+1,-1}.

The inverse image of the 24-element octahedral rotation group is the binary octahedral group 2O, of order 48. T314's script constructs its 48 unit quaternions exactly, using coordinates in Z[sqrt(2)]/2:

- 8 elements: ±1, ±i, ±j, ±k;
- 16 elements: (±1 ± i ± j ± k)/2;
- 24 elements with exactly two nonzero coordinates, each ±1/sqrt(2).

The script checks:
- exactly 48 distinct elements;
- norm one for every element;
- closure under Hamilton multiplication;
- exactly 24 distinct rotations under quaternion conjugation of the three coordinate axes;
- the two-element central kernel {+1,-1}.

This certifies the finite quaternionic lift of the octahedral rotation group. It does not show that the physical PSU oscillators execute these rotations.

A 360-degree rotation lifts from q to -q, while 720 degrees returns to q. This is the standard spinorial double-cover property, not evidence by itself for a new physical spin degree of freedom in the PSU model.

## 6. Important cardinality obstruction: 48 is not 64

The binary octahedral group has 48 elements, while Q6 has 64 states. Therefore there is no bijection between the elements of 2O and Q6 states.

A map from 2O into Q6 could still be defined as a non-bijective encoding, or one could study an action of 2O on a 64-element set, but either construction must be explicitly specified and checked. It must not be inferred from the common appearance of 8, 24, 48, and 64.

Potential next mathematical questions:
1. Does the octahedral group O act on a naturally defined 64-element Q6 state set?
2. Can its action preserve the Q6 partition 1+7+7+49?
3. Is there a geometrically justified orbit decomposition, rather than an arbitrary labeling?
4. Does the PSU surface/volume split correspond to any Q6 subcomplex or chain-complex decomposition?

The answers are OPEN in T314.

## 7. Relationship to T308 and T313

- T308 gives a rational candidate for eight spherical sections with tetrahedral normal axes and incidence graph K_{2,2,2,2}.
- T313 reconstructs four ideal centerline sections from the supplied Kabai excerpt and shows an exact similarity to the T308 normalization **only if** the missing antipodal half is present in the complete notebook.
- T314 uses the tetrahedral frame to identify the relevant octahedral symmetry and its quaternionic lift. It does not promote the conditional Kabai completion to a source-verified fact.

## 8. Reproducibility

Run:

    python3 scripts/audits/t314_psu_quaternionic_spin.py

The script uses only the Python standard library. It checks the exact rational PSU count at r/r_l=4 and the finite binary-octahedral quaternion group. Its PASS result is limited to those algebraic checks; it does not validate the full Kabai notebook, a Q6 action, or a physical theory.

## 9. Epistemic ledger

| Claim | Status |
|---|---|
| eta=64 and R=64 at r=2l=4r_l, using the article's definitions | EXACT_ARITHMETIC |
| Phi=1 at that radius | EXACT_ARITHMETIC |
| The 64 PSU counts are a literal exact packing/tiling | OPEN / NOT ESTABLISHED |
| Q6 has 64 states | EXACT_COMBINATORIAL |
| PSU counts and Q6 have equal cardinality at the stated radius | EXACT_NUMERICAL_MATCH |
| A structure-preserving PSU-to-Q6 map exists | OPEN |
| Four supplied Kabai normals form a regular tetrahedral frame | EXACT_ALGEBRA (excerpt model) |
| The complete Kabai notebook contains the antipodal four-circle half | OPEN |
| The proper octahedral group is S4 of order 24 | EXACT_GROUP_THEORY |
| Its binary quaternionic lift 2O has order 48 | EXACT_GROUP_THEORY |
| T314 script verifies 2O closure and the 24-element quotient | COMPUTATIONAL_EXACT_CHECK |
| 2O is bijective with Q6 | FALSE (48 != 64) |
| A natural action of O or 2O on Q6 preserves the Q6 structure | OPEN |
| The PSU construction is a physically validated quantum-gravity model | NOT ESTABLISHED BY THIS AUDIT |

## 11. A natural S4 action on Q6

Write the Q6 state space as

    Q6 = V x V*,   V = F_2^3,

using the standard basis of V and the dual basis of V*. Let e1=(1,0,0), and define

    H = Stab_GL(V)(e1).

Then |GL(3,2)|=168 and |H|=24. In block form, elements of H are

    [ 1  a  b ]
    [ 0  c  d ]
    [ 0  e  f ]

with the lower-right 2x2 block invertible. Thus H is the affine group
AGL(2,2) = 2^2 : GL(2,2), which acts faithfully on the four points of F_2^2;
since |AGL(2,2)|=24, H is isomorphic to S4.

Use the natural action on V and the contragredient action on V*:

    g . (x,y) = (g x, (g^{-1})^T y).

The transpose-inverse map is an automorphism of GL(3,2), so this is a genuine
diagonal action of the same abstract S4 on V and V*. The point stabilizer
S4 < GL(3,2) and the transpose-inverse (dual) octahedral subgroup are
standard finite-group constructions; see Ramras, *Connectivity of the Coset
Poset* (2002), Lemma 4.3.27 and Facts 4.3.26–4.3.28.

### 11.1 Preservation of the Q6 coarse partition

The four subsets

    B00 = {(0,0)}                         size 1
    BL  = {(x,0): x != 0}                 size 7
    BR  = {(0,y): y != 0}                 size 7
    Bmix= {(x,y): x != 0 and y != 0}      size 49

are invariant under this action, because invertible linear maps and their
contragredients preserve zero and nonzero vectors in each factor.

Therefore the Q6 partition 1+7+7+49 is preserved setwise by this S4 action.

### 11.2 Exact orbit decomposition

An exhaustive exact enumeration over F_2 gives the following 11 orbits.
Vectors are encoded as three-bit integers (1=001, 2=010, 3=011, 4=100, ...);
the pairs shown are orbit representatives (x,y).

| Block | Representative | Orbit size |
|---|---:|---:|
| B00 | (0,0) | 1 |
| BR | (0,1) | 4 |
| BR | (0,2) | 3 |
| BL | (1,0) | 1 |
| Bmix | (1,1) | 4 |
| Bmix | (1,2) | 3 |
| BL | (2,0) | 6 |
| Bmix | (2,1) | 12 |
| Bmix | (2,2) | 12 |
| Bmix | (2,3) | 12 |
| Bmix | (2,4) | 6 |

The orbit-size multiset is

    1, 1, 3, 3, 4, 4, 6, 6, 12, 12, 12

and sums to 64. In particular:
- the left 7-state block splits as 1+6;
- the dual/right 7-state block splits as 3+4;
- the mixed 49-state block splits as 4+3+12+12+12+6.

This is stronger than a bare cardinality coincidence: it is an explicit group action
preserving the four Q6 sectors. It is not yet a geometric PSU-to-Q6 identification,
and it does not show that the 11 orbits correspond to physical PSU cells.

### 11.3 Relation to the binary-octahedral lift

The subgroup H is an octahedral S4. From the quaternionic construction in §5,
the binary octahedral group 2O fits into the central extension

    1 -> {+1,-1} -> 2O -> O ~= S4 -> 1.

Compose this quotient map with the faithful S4 action on Q6 above. This gives
an exact 2O action on the 64 Q6 states, but its kernel is precisely the central
{+1,-1}. Consequently the 2O-orbits are the same 11 orbits listed above.

This is the key spinorial limitation: in this induced action, q and -q produce
the same permutation of Q6 states. The Q6 action captures the octahedral
rotation but forgets the sign distinguishing the two spin lifts. A
spin-sensitive extension of the state space or a different representation
would be needed to make the central element act nontrivially; such a
construction is OPEN and is not asserted here.

### 11.3 Reproducibility

Run:

    python3 scripts/audits/t314_s4_q6_orbits.py

The standard-library script constructs GL(3,2), the 24-element point stabilizer,
the contragredient action, and all 64 orbits. It checks subgroup closure, the
homomorphism action, invariance of all four coarse blocks, disjointness and
coverage of the orbit partition, and the exact orbit sizes above.

## 12. Updated epistemic ledger

| Claim | Status |
|---|---|
| H=Stab_GL(3,2)(e1) has order 24 and is isomorphic to S4 | EXACT_GROUP_THEORY |
| g.(x,y)=(gx,(g^-1)^T y) defines an S4 action on V x V* | EXACT_GROUP_ACTION |
| The Q6 partition 1+7+7+49 is invariant under this action | EXACT_PROOF + COMPUTATIONAL_CHECK |
| The action has exactly 11 orbits of sizes 1,1,3,3,4,4,6,6,12,12,12 | COMPUTATIONAL_EXACT_CHECK |
| The 11 orbits have an established PSU physical interpretation | OPEN |
| The S4 action is the same thing as the 48-element binary-octahedral group 2O | FALSE (different groups and orders) |
| A structure-preserving embedding of PSU surface/volume data into Q6 exists | OPEN |

## 10. References

1. Inés Urdaneta, *The Generalized Holographic Model, Part II: Quantum Gravity and the Holographic Mass Solution*, International Space Federation: https://spacefed.com/physics/the-generalized-holographic-model-part-ii-quantum-gravity-and-the-holographic-mass-solution/
2. Nassim Haramein, *Quantum Gravity and the Holographic Mass* (2012), ISF research record: https://spacefed.com/isf-research/quantum-gravity-and-the-holographic-mass/
3. John Voight, *Quaternion Algebras*, section on finite quaternionic unit groups / binary octahedral group: https://jvoight.github.io/quat/quat-book-v0.9.15.pdf
4. T313, PR #1718: https://github.com/fabianleonaressi95/theorem/pull/1718
5. T308, PR #1713: https://github.com/fabianleonaressi95/theorem/pull/1713
6. Daniel A. Ramras, *Connectivity of the Coset Poset* (2002), Lemma 4.3.27 and Facts 4.3.26–4.3.28: https://arxiv.org/abs/math/0208176
