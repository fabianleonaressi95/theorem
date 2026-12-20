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
| Restrictions to embedded \(S_4,S_3,7{:}3\) | SCRIPTED; GAP EXECUTION PENDING |
| A 2D constituent in a subgroup restriction | TO BE READ FROM GAP OUTPUT; NOT ASSUMED |
| Identification of a subgroup constituent with a PSU/Anti-Twin sheet label | OPEN; distinct structures until an intertwiner is proved |
