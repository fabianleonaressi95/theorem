# Q6-REP-002 — PSL(2,7) representation atlas and Q6 comparison

**Status: EXACT CHARACTER-TABLE CHECK (scripted GAP audit) + CONDITIONAL INTERPRETATION.**
This is an additive research note. It does not alter the characteristic-two
Q6 certificate, does not claim a characteristic-zero lift of its modules,
and does not identify representation dimensions with observed particle species.

## 1. Ordinary complex irreducible representations

The group
\[
GL(3,2)\cong PSL(3,2)\cong PSL(2,7)
\]
has order 168 and six ordinary irreducible complex representations, with
degree multiset
\[
1,\;3,\;3,\;6,\;7,\;8,
\qquad
1^2+3^2+3^2+6^2+7^2+8^2=168.
\]
The two inequivalent 3-dimensional representations are complex conjugates
(often denoted \(3\) and \(\bar 3\)); the 6, 7 and 8 dimensional
representations are real. This is the characteristic-zero character
theory, not the characteristic-two MeatAxe output.

The GAP script
\texttt{scripts/audits/q6\_psl27\_character\_atlas.g}
loads the library character table \texttt{L3(2)}, checks the degree
multiset and sum-of-squares identity, and decomposes every unordered
irreducible tensor product by exact character inner products. It then
checks the direct-product degree-square identity.

Run:
\`\`\`sh
gap -q scripts/audits/q6_psl27_character_atlas.g
\`\`\`

## 2. The left-right product group

For
\[
G=PSL(2,7)_L\times PSL(2,7)_R,
\qquad |G|=28224,
\]
every irreducible complex representation is an outer tensor product
\[
\rho_i\boxtimes\rho_j,
\qquad
\dim(\rho_i\boxtimes\rho_j)=d_i d_j.
\]
There are 36 irreducibles and the sum of their squared dimensions is
\(168^2=28224\). The dimension grid includes
\[
3\times3=9,\quad 3\times6=18,\quad
6\times6=36,\quad 7\times7=49.
\]
These dimensions provide a useful comparison atlas for the Q6 orbit
sizes \(1,7,7,49\), and for the recorded 9D and 36D objects. A dimension
coincidence is only a candidate for an intertwiner test; it is not an
isomorphism statement.

## 3. Critical distinction: seven points versus the 7-dimensional irrep

The natural action of \(GL(3,2)\) on the seven nonzero vectors of
\(\mathbb F_2^3\) is a 7-point permutation representation. Over
characteristic zero it decomposes as
\[
\mathbb C^7\cong\mathbf1\oplus V_6.
\]
It is therefore not the irreducible 7-dimensional representation of
\(PSL(2,7)\). This distinction matters when interpreting the two
7-element Q6 coordinate orbits. The 49 mixed orbit is the product of
the two 7-point sets, so its permutation module is structurally
\((\mathbf1\oplus V_{6,L})\boxtimes
(\mathbf1\oplus V_{6,R})\), not automatically the irreducible
\(7_L\boxtimes7_R\) of dimension 49.

The 49-dimensional irreducible \(7_L\boxtimes7_R\) is a separate
representation candidate. The existing Q6 permutation action should be
decomposed by its actual characters before matching these two objects.

## 4. Bridge to the recorded characteristic-two audit

The existing Q6 audit is over \(\mathbb F_2\). It records a 60D quotient
with composition-factor profile \(3^8+9^4\), four 3D simple isomorphism
classes \(T_L,T_L^*,T_R,T_R^*\) each occurring twice, and a 36D
indecomposable component with a full-rank tensor-product intertwiner
between specified 6D left- and right-supported modules.

Do not identify those finite-field composition factors with the ordinary
complex irreducibles solely from their dimensions. In particular:

- characteristic 2 divides \(|PSL(2,7)|=168\), so Maschke's theorem
  does not imply semisimplicity;
- duality and absolute irreducibility over \(\mathbb F_2\) do not by
  themselves supply a complex unitary realization;
- the 36D finite-field tensor intertwiner is not yet a characteristic-zero
  unitary intertwiner;
- the four 9D factors must be compared with the four possible
  \(3_L^{(\ast)}\boxtimes3_R^{(\ast)}\) types by explicit character,
  generator and intertwiner calculations.


## 4A. Exact complex decomposition of the 64-state Q6 permutation module

For one factor, the eight vectors of \(\mathbb F_2^3\) split into the
fixed zero vector and the seven nonzero vectors. The latter form a
transitive 7-point action. For an element of order 1, 2, 3, 4, or 7,
the number of fixed nonzero vectors is respectively 7, 3, 1, 1, or 0.
The resulting permutation character is
\[
\chi_{7\text{-perm}}=\mathbf1+\chi_6,
\]
where \(\chi_6\) is the degree-six irreducible character of
\(PSL(2,7)\). Thus the full 8-point permutation module is
\[
\mathbb C[\mathbb F_2^3]\cong
2\mathbf1\oplus V_6.
\]

The 64-point action is the external product of the two 8-point actions:
\[
\mathbb C[X]\cong
(2\mathbf1_L\oplus V_{6,L})\boxtimes
(2\mathbf1_R\oplus V_{6,R}).
\]
Expanding gives the exact semisimple complex decomposition
\[
\boxed{\mathbb C^{64}\cong
4(\mathbf1_L\boxtimes\mathbf1_R)
\oplus2(V_{6,L}\boxtimes\mathbf1_R)
\oplus2(\mathbf1_L\boxtimes V_{6,R})
\oplus(V_{6,L}\boxtimes V_{6,R}).}
\]
The dimensions are \(4+12+12+36=64\).

Equivalently, splitting by the four product orbits gives:
- the singleton orbit: \(\mathbf1\);
- the left 7-point orbit: \(\mathbf1\oplus V_{6,L}\);
- the right 7-point orbit: \(\mathbf1\oplus V_{6,R}\);
- the mixed 49-point orbit:
  \(\mathbf1\oplus V_{6,L}\oplus V_{6,R}
  \oplus(V_{6,L}\boxtimes V_{6,R})\).

The four orbit-constant vectors form the full four-dimensional
trivial-isotypic subspace. Therefore the complex quotient by this
subspace is
\[
\boxed{Q_{\mathbb C}\cong
2(V_{6,L}\boxtimes\mathbf1_R)
\oplus2(\mathbf1_L\boxtimes V_{6,R})
\oplus(V_{6,L}\boxtimes V_{6,R}),}
\]
of dimension \(12+12+36=60\).

The script
\texttt{scripts/audits/q6\_q64\_complex\_permutation\_decomposition.g}
checks the seven-point character identity from fixed-vector counts using
the GAP \texttt{L3(2)} character table, then checks the 64- and 60-
dimensional expansions. This is a characteristic-zero calculation. It
does **not** replace or reinterpret the separate characteristic-two
MeatAxe profile \(3^8+9^4\).

**Important comparison:** the characteristic-zero quotient has
composition as a direct sum of dimensions \(6,6,6,6,36\), while
the modular characteristic-two quotient has recorded composition
factors \(3^8+9^4\). These are not contradictory: the coefficient
field has changed, and characteristic 2 divides the group order 168.
There is no canonical dimension-by-dimension identification between
these two lists. A lift or integral lattice comparison remains OPEN.

This comparison has a further consequence: the characteristic-zero
64-state permutation module contains no 9-dimensional irreducible
constituent. Therefore the four 9D factors in the characteristic-two
quotient cannot be read as ordinary complex \(3_L\boxtimes3_R\)
constituents of this same permutation module. Any characteristic-zero
interpretation of those modular factors would require a separate lift
and a proof that the relevant module structure survives it. The
36-dimensional constituent is dimension-compatible with the recorded
finite-field \(W_{36}\), but dimension compatibility alone does not
identify the representations.

## 5. Particle-physics interpretation: what is and is not licensed

A finite flavour group can organize families or multiplets. The
dimensions \(1,3,\bar3,6,7,8\) are therefore useful candidate
representation labels for a flavour-sector model. But they are not
particle assignments:

- a flavour triplet can describe three components of a family multiplet;
  it does not imply three new neutrino species;
- a singlet is invariant under the flavour group, not automatically a
  sterile neutrino;
- a sextet, septet or octet needs a specified field content, gauge
  quantum numbers, Lorentz representation and invariant Lagrangian;
- Standard Model gauge charges and anomaly constraints remain
  independent requirements.

The neutrino-sector ansatz in
\texttt{docs/research/PSU\_ANTI\_TWIN\_NEUTRINO\_GAP\_SECTORS.md}
remains conditional. The two PSU/Anti-Twin sheet labels are not a
2-dimensional irreducible of \(PSL(2,7)\).

## 6. Next exact computational checkpoints

1. Reconstruct the 7-point permutation character from the pinned
   \(GL(3,2)\) generators and verify \(1+6\) by character inner
   products.
2. Construct the actual \(S_4\), \(S_3\), and \(7{:}3\) subgroups
   and compute restrictions of all six ordinary irreducibles.
3. Compute the complex character of the 64-point Q6 action and its
   decomposition under \(G_L\times G_R\); compare with the orbit
   decomposition and the \(3\times3\), \(6\times6\), and
   \(7\times7\) candidate channels.
4. Only after a pinned integral/characteristic-zero lift is constructed,
   compare the GAP 3D/9D/36D modules with the ordinary complex atlas.
5. For a particle model, construct invariant Yukawa/Majorana operators
   and verify gauge invariance, Hermiticity and the required PMNS limit.

## 7. Epistemic register

| Statement | Status |
|---|---|
| Ordinary degree multiset \(1,3,3,6,7,8\) | STANDARD CHARACTER-THEORY DATA; checked by GAP script |
| Tensor-product multiplicities from character inner products | EXACT COMPUTATION when script passes |
| 36 irreducibles of the product group and degree-square sum | EXACT ALGEBRAIC CONSEQUENCE |
| Q6 orbit module equals the irreducible 49D outer tensor product | NOT CLAIMED |
| Characteristic-zero lift of the recorded GF(2) modules | OPEN |
| Identification of any irrep with a specific particle | OPEN / MODEL-DEPENDENT |
| New neutrino coupling or experimental prediction | OPEN |

## References

- Character table and tensor-product decomposition framework:
  GAP character table library, table \texttt{L3(2)}; J. Adams,
  *Character tables for GL(2), SL(2), PGL(2), and PSL(2) over a finite
  field* (for the general character-table method).
- A worked PSL(2,7) representation and SU(3) branching discussion:
  \texttt{UFIFT-HEP-07-13}, section 4 (explicit PSL(2,7) irreducibles
  and branching data).
- The Q6 finite-field baseline:
  \texttt{research/q6\_representation\_audit/README.md} and
  \texttt{research/q6\_representation\_audit/01\_permutation\_module\_quotient.md}.


## 8. Restriction to embedded subgroups: next branching audit

The full group \(PSL(2,7)\) has no irreducible representation of degree
2: its ordinary irreducible degree list is \(1,3,3,6,7,8\).
A two-dimensional representation can nevertheless occur after restricting
an irreducible representation to a proper subgroup. This is the correct
place to test whether a doublet-like sector appears; it must not be
described as a 2D irrep of the full group.

The new script
\texttt{scripts/audits/q6\_psl27\_subgroup\_restrictions.g}
selects actual embedded subgroup representatives of orders 24, 6, and
21 inside \(GL(3,2)\), corresponding to the subgroup types
\(S_4\), \(S_3\), and \(7{:}3\). It computes the class fusion from
each embedded subgroup into the ambient matrix group and restricts all
six ordinary irreducible characters. Multiplicities are obtained from
exact character inner products against the subgroup's irreducible
characters, followed by integrality, nonnegativity, and dimension checks.

Run:

\`\`\`sh
gap -q scripts/audits/q6_psl27_subgroup_restrictions.g
\`\`\`

This is deliberately an embedded-subgroup calculation rather than a
dimension-only branching guess. The subgroup representatives are found
by order among conjugacy classes of subgroups; the script checks their
orders and containment before restricting characters. If GAP cannot
resolve a class fusion or a subgroup type, it stops with an error rather
than silently substituting an abstract isomorphic table.

**Interpretive boundary:** a 2D constituent in an \(S_3\) or \(S_4\)
restriction would be a representation of that subgroup, not of
\(PSL(2,7)\). It becomes a candidate Q6/PSU sector only after an
explicit subgroup action on the relevant state space and compatible
intertwiner are constructed. It is not, by itself, evidence for a
particle doublet.

## 9. Updated epistemic register

| Statement | Status |
|---|---|
| Full-group ordinary irreducible degrees contain no 2D irrep | EXACT CHARACTER-THEORY FACT |
| Ordinary complex restrictions to embedded \(S_4,S_3,7{:}3\) | EXACT GAP AUDIT; user-executed PASS (Q6-REP-004) |
| A 2D constituent in a subgroup restriction | TO BE READ FROM GAP OUTPUT; NOT ASSUMED |
| Identification of a subgroup constituent with a PSU/Anti-Twin sheet label | OPEN; distinct structures until an intertwiner is proved |


## 10. Branching of the 6D factors and the 36D mixed constituent

The subgroup script now reports the restriction of the ordinary
six-dimensional irreducible \(V_6\) to each embedded subgroup. If
\[
V_6\!\downarrow_H\cong\bigoplus_i m_i\,W_i
\]
for irreducible complex \(H\)-modules \(W_i\), then the restriction
of the 36-dimensional Q6 constituent is forced by the external tensor
product:
\[
(V_{6,L}\boxtimes V_{6,R})\!\downarrow_{H_L\times H_R}
\cong\bigoplus_{i,j}m_i^{(L)}m_j^{(R)}
(W_i\boxtimes W_j).
\]
For the same subgroup type on both sides, the multiplicity matrix is
the outer product \((m_i m_j)_{i,j}\). The updated GAP script prints
this matrix for \(S_4\), \(S_3\), and \(7{:}3\), in addition to
the restrictions of all six full-group irreducibles.

This gives a direct and reproducible branching prediction for the
36D characteristic-zero constituent without pretending that it is
already the modular \(W_{36}\) module. The archived GF(2) intertwiner
proves an isomorphism between the recorded finite-field 36D component
and its specified tensor product over GF(2); it does not identify that
module with the complex 36D constituent. A characteristic-zero lift
and a compatible lattice/intertwiner are still required.

### What the branching can and cannot say about the 3D sectors

The four 3D composition-factor types recorded by the modular audit
are modules over \(\mathbb F_2\), supported on the left/right factors
and their duals. The complex branching table of \(V_6\) is a
characteristic-zero object. Comparing their dimensions after
restriction is not a valid identification: one must first construct
the subgroup matrices on the modular 3D factors and then compute
intertwiner spaces over a common field, or supply an explicit integral
model permitting base change.

Accordingly, this checkpoint is divided into two separate outcomes:

- **EXACT CHARACTER-THEORY CONSEQUENCE:** the branching of the complex
  36D constituent is the outer product of the two 6D branching
  multiplicity vectors.
- **OPEN:** matching any resulting subgroup constituent to the
  modular \(T_L,T_L^*,T_R,T_R^*\) modules, to a PSU sheet degree of
  freedom, or to a particle multiplet.

No 2D constituent is presumed. Its presence and multiplicity must be
read from the GAP output for the relevant subgroup, and even then it
belongs to that subgroup, not to the full \(PSL(2,7)\).


## 11. Characteristic-two restriction audit for the four 3D simple types

The modular Q6 audit identifies four absolutely irreducible 3D types over
\(\mathbb F_2\): natural and contragredient modules supported on the
left and right factors, denoted \(T_L,T_L^*,T_R,T_R^*\). The script
\texttt{scripts/audits/q6\_mod2\_three\_dimensional\_restrictions.g}
enumerates all 16 subspaces of \(\mathbb F_2^3\) and tests invariance
under generators of embedded subgroup representatives of types
\(S_4,S_3,7{:}3\).

**User-executed GAP result: PASS.** The exact invariant-subspace counts,
listed in dimension order \(0,1,2,3\), are:

| Restriction | Natural | Dual |
|---|---:|---:|
| \(S_4\) | \(1,1,0,1\) | \(1,0,1,1\) |
| \(S_3\) | \(1,1,1,1\) | \(1,1,1,1\) |
| \(7{:}3\) | \(1,0,0,1\) | \(1,0,0,1\) |

Thus the natural restriction to the selected \(S_4\) has one invariant
line and no invariant plane; the dual has one invariant plane and no
invariant line. Both restrictions to the selected \(S_3\) have one
invariant line and one invariant plane. All four restrictions to
\(7{:}3\) have no proper nonzero invariant subspace and are therefore
irreducible over \(\mathbb F_2\).

**Factor-support clarification.** The output labels \(T_L/T_R\) and
\(T_L^*/T_R^*\) in Q6-REP-005 are duplicate computations of the same
one-factor matrix action. They do not independently test two different
representations of the product group. The mathematical distinction is
the support convention:
\[
T_L(h_L,h_R)=h_L,\qquad T_R(h_L,h_R)=h_R,
\]
with the dual actions given by inverse transpose. The same subgroup
calculation applies to the corresponding left and right copies by
factor symmetry; Q6-REP-005's duplicated print labels must not be read
as four independent matrix constructions.

The coefficient field remains \(\mathbb F_2\). These restrictions
do not identify modular modules with ordinary complex branching
constituents, PSU sheet states, or physical particle multiplets.

## 12. Invariant complements and splitting: Q6-REP-006

Q6-REP-005 establishes the invariant-subspace profiles but does not
determine whether the resulting submodules have invariant complements.
The follow-up script
\texttt{scripts/audits/q6\_mod2\_three\_dimensional\_splitting.g}
tests every possible complementary subspace among the 16 subspaces of
\(\mathbb F_2^3\), using exact intersection and sum dimensions.

For an invariant subspace \(U\), an invariant complement is a
submodule \(W\) satisfying
\[
V=U\oplus W,\qquad U\cap W=0,\quad U+W=V.
\]
This is the finite-dimensional splitting test; it does not assume
Maschke semisimplicity (which is unavailable because the characteristic
2 divides the subgroup orders).

Run:

```sh
gap -q scripts/audits/q6_mod2_three_dimensional_splitting.g
```

**Status: EXACT GAP AUDIT; user-executed PASS (Q6-REP-006).** The
user ran the committed script successfully. For the selected \(S_4\)
embedding, the natural invariant line has zero invariant complements,
and the dual invariant plane has zero invariant complements. These are
nonsplit restrictions relative to those submodules. For the selected
\(S_3\) embedding, both natural and dual modules have one invariant
line and one invariant plane, each with one invariant complement; the
line and plane have zero intersection and span the full 3D module.
Thus both restrictions split as a direct sum of dimensions \(1+2\).
For the selected \(7{:}3\) embedding, both natural and dual modules
have no proper nonzero invariant subspaces and remain irreducible.
The script terminates with `PASS: invariant complements tested by exact
GF(2) subspace operations.`

The expected interpretation, conditional on its output, is:
- for \(S_4\), absence of a complementary invariant plane to the
  natural invariant line would give a nonsplit extension
  \(0\to 1\to T\to 2\to0\); dually, absence of an
  invariant line complementing the dual invariant plane gives
  \(0\to 2\to T^*\to1\to0\);
- for \(S_3\), a line and plane that intersect trivially and sum to
  the full module give a direct sum \(1\oplus2\); if the line is
  contained in the plane, they instead form a composition series and
  the extension is nonsplit precisely when no invariant complement
  exists.

The labels \(1\) and \(2\) here denote dimensions of
\(\mathbb F_2\)-modules, not ordinary complex irreducible
representations of \(PSL(2,7)\).


## 13. Singer cycles, Fano points, and the 49-state mixed orbit: Q6-REP-007

The script
\texttt{scripts/audits/q6\_singer\_fano\_product\_orbit.g}
constructs an element \(s\in GL(3,2)\) of order 7 and an element
\(r\) of order 3 satisfying
\[
s^7=1,\qquad r^3=1,\qquad rsr^{-1}=s^2.
\]
The induced action of \(s\) on the seven nonzero vectors of
\(\mathbb F_2^3\) is checked to be a single orbit of length 7.
This is the Singer-cycle action on the points of \(PG(2,2)\), the
Fano plane. The generated subgroup \(\langle s,r\rangle\) is
checked to have order 21, giving the embedded Frobenius group
\(7{:}3\), the normalizer structure associated with the Singer cycle.

For the mixed Q6 sector, the script constructs two independent
permutations: \(s_L\) acts on the left Fano coordinate while fixing
the right coordinate, and \(s_R\) acts on the right coordinate while
fixing the left. They generate
\[
C_{7,L}\times C_{7,R}\cong C_7\times C_7,
\qquad |C_7\times C_7|=49.
\]
The script verifies that this product group has a single orbit of
length 49 on the Cartesian product of the two seven-point sets.
This is the regular product action underlying the Q6 mixed orbit:
\[
1+7_L+7_R+49_{LR}=64.
\]

**Important distinction:** the diagonal cyclic subgroup generated by
\((s_L,s_R)\) alone has orbits of length 7, not 49. The full 49-state
orbit requires the two independent generators \((s_L,1)\) and
\((1,s_R)\). The 49-state transitivity is therefore an exact statement
about the product group \(C_7\times C_7\), not about one diagonal
Singer element.

Run:

\`\`\`sh
gap -q scripts/audits/q6_singer_fano_product_orbit.g
\`\`\`

**Status: SCRIPT COMMITTED; GAP EXECUTION PENDING.** The expected
checks are the Singer order-7 action, the Frobenius normalizer relation,
the subgroup order 21, and the regular 49-point product orbit. The
result remains pending until the script is run successfully in GAP.

Epistemic boundary: these are finite-group and finite-geometry
certificates. They establish the combinatorial action on the two Fano
point sets; they do not identify the 49 states with the irreducible
49-dimensional complex representation, nor do they establish a
physical interpretation.
