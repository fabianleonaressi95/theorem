# Q6 and Majorana modes: Clifford audit v0.1

## Exact algebraic connection

Six Majorana generators obey

\[
\gamma_i^\dagger=\gamma_i,\qquad
\{\gamma_i,\gamma_j\}=2\delta_{ij}I.
\]

The standard complex irreducible representation of \(Cl_6\) has dimension 8. Its 15 bivectors

\[
M_{ij}=\frac12\gamma_i\gamma_j,\qquad 0\leq i<j<6,
\]

are anti-Hermitian and satisfy the \(\mathfrak{so}(6)\) commutation relations. Thus \(\binom62=15=\dim\mathfrak{so}(6)\). This gives a genuine algebraic interpretation of the factor 15.

Six Majoranas form three complex fermionic modes, hence three independent occupation-parity bits, not five.

## Conditional obstruction for the Q6 syndrome decomposition

Assume a 64-dimensional representation factors as

\[
\mathbb C^{64}\cong\mathbb C^8_{\rm spinor}\otimes
\mathbb C^8_{\rm multiplicity},
\]

with the full \(Cl_6\) acting irreducibly on the first factor and trivially on the second. Any syndrome observable commuting with the full \(Cl_6\) action must act on the 8-dimensional multiplicity factor.

Five independent commuting binary observables require \(2^5=32\) nonempty joint eigenspaces, impossible in dimension 8. Thus the five CSS syndrome bits cannot all lie in this commutant under this particular tensor-factor ansatz.

This is an exact obstruction to the naive ansatz, not a no-go theorem for every Majorana realization.

## What is and is not proved

**Exact certificate:** six explicit Clifford generators; 15 bivectors; the \(\mathfrak{so}(6)\) commutators; three independent fermion parities; the conditional dimension obstruction.

**OPEN:** canonical identification of Majorana directions with Q6 axes; mapping the certified CSS \(X_L,Z_L\) to Majorana words; representing all five syndrome bits in a different Majorana construction; mapping bivectors to actual DQI resources; physical Majorana zero modes.

The factor 15 is structurally compatible with \(\mathfrak{so}(6)\), but this does not prove that the 900-resource factorization is Majorana-derived.

Run:
- \`python scripts/audit_q6_majorana_clifford.py\`
- \`python -m unittest tests.test_q6_majorana_clifford -v\`

Epistemic status: Clifford representation = EXACT_CERTIFICATE; identification with the specific Q6 CSS code = OPEN; DQI reduction = OPEN.


## Constructive joint model follow-up (v0.2)

A separate exact finite-dimensional construction now tests the alternative suggested
by the conditional no-go: allow the five sector observables to fail to commute with
the full Majorana algebra, while preserving the logical qubit.

Take
\[
\mathcal H=\mathbb C^8\otimes\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2
\cong\mathbb C^{64}.
\]
The first factor carries the irreducible six-generator \(Cl_6\) representation.
Dress each Majorana generator by a diagonal Pauli \(Z\)-word on the next two
qubits; these dressings commute pairwise, so the six dressed generators still
satisfy the exact Clifford relations. The final qubit is untouched.

Choose five commuting involutions: three independent diagonal Pauli observables
inside the 8D spinor factor and one on each dressing qubit. Their joint eigenspaces
give exactly 32 sectors of dimension 2. Define logical \(X_L,Z_L\) as Pauli
operators on the untouched final qubit. They commute with all five sector
observables and all six dressed Majoranas.

At least one Majorana fails to commute with the sector observables. This is
intentional: the construction escapes the earlier commutant-only obstruction
without contradicting it.

### Epistemic status

- **EXACT_CONSTRUCTIVE_MODEL:** six Clifford generators, five independent
  commuting sector observables, 32 two-dimensional sectors, and a preserved
  logical Pauli pair coexist on \(\mathbb C^{64}\).
- **NOT YET PROVED:** that these operators arise canonically from the Q6 cube,
  the previously certified CSS code \([[192,1,6]]\), or its antipodal logical
  operators.
- **OPEN:** identify the five involutions with the actual Q6 syndrome
  construction and identify the final two-dimensional factor with the
  previously found logical qubit by an explicit intertwiner.
- **OPEN:** derive the Fano factor 12 and the 900 DQI resource correspondence.

The construction is an existence witness, not a physical Majorana device,
not a topological-superconductor claim, and not a semantics-preserving DQI
circuit reduction.


## Q6-coordinate realization and literature audit (v0.3)

The earlier 64D joint model can be placed on the already-used Q6 source basis, rather
than treated as an unrelated abstract 64D space. Use the explicit splitting already
present in the Q6-to-CSS isometry:
\[
v=e_0,\qquad \chi(x)=x_0,\qquad
x=(x_0;x_1,\ldots,x_5).
\]
Order tensor factors as \((x_1,x_2,x_3,x_4,x_5,x_0)\). Then
\[
\mathbb C[Q_6]\cong (\mathbb C^2)^{\otimes 5}\otimes\mathbb C^2
\cong \mathbb C^{32}\otimes\mathbb C^2.
\]
The five commuting sector observables are the coordinate phase operators
\[
S_j|x\rangle=(-1)^{x_j}|x\rangle,\quad j=1,\ldots,5.
\]
The logical Pauli pair is the source pair associated with the selected
\((v,\chi)\) splitting: \(X_v\) flips \(x_0\), and \(Z_\chi\) phases by
\((-1)^{x_0}\). This is precisely the source factorization used by the merged
Q6-to-CSS isometry PR #1522; that isometry intertwines this logical pair with the
certified antipodal CSS logical pair.

The joint Majorana matrices in the script are now interpreted on this ordered
Q6 coordinate Hilbert space. Their six Clifford relations and commutation with
the logical pair are checked as matrices. The five joint-sector projectors are
computed explicitly as
\[
P_y=\prod_{j=1}^5\frac{I+(-1)^{y_j}S_j}{2},
\]
and their idempotence and ranks are checked, rather than assigning the sector
dimensions by construction. The result is 32 projectors of rank 2.

**Scope correction:** this establishes an explicit Majorana/Clifford operator
model on the Q6 *source* Hilbert space and transports its logical pair through
the already-certified isometry. It does not yet prove that the transported
Majorana operators are geometrically local CSS Pauli operators on the 192 edge
qubits, nor that they are physical Majorana zero modes. The chosen splitting
\((v,\chi)=(e_0,x_0)\) is the same explicit, noncanonical splitting used in
PR #1522. It is not a newly proved canonical choice.

### Literature comparison

1. **Clifford / spin geometry.** In six Euclidean dimensions,
   \(\mathrm{Spin}(6)\cong\mathrm{SU}(4)\); the complex Dirac spinor has
   dimension 8 and splits into two chiral 4-dimensional spinors under
   \(\mathrm{Spin}(6)\). The 15 bivectors are the Lie algebra generators
   of \(\mathfrak{so}(6)\). This is standard representation theory, not a
   new Q6 result.
2. **Majorana zero modes.** Das Sarma, Freedman and Nayak review the Majorana
   operator algebra, parity constraint, and non-Abelian braiding proposals
   (npj Quantum Information 1, 15001 (2015), DOI:
   10.1038/npjqi.2015.1). Six abstract Clifford generators alone do not
   establish spatially separated zero modes, a superconducting gap, protected
   degeneracy, or braiding.
3. **Fermionic computation.** O'Brien, Rożek and Akhmerov explain the
   distinction between fermionic modes and qubit encodings, including the
   parity constraint and Jordan–Wigner overhead (Phys. Rev. Lett. 120,
   220504 (2018), DOI: 10.1103/PhysRevLett.120.220504).
4. **CSS / homology.** The CSS logical operators are homology/cohomology
   classes of the associated chain complex. The Q6 code's 192 edge-qubit
   operators therefore require an explicit chain-level or Pauli-level
   intertwiner; a 64D source-space Clifford model is not itself that
   identification.
5. **Homological quantum codes.** Bombin and Martin-Delgado, "Homological
   error correction: Classical and quantum codes", *J. Math. Phys.* 48,
   052105 (2007), DOI 10.1063/1.2731356, establish the homological
   framework for quantum codes. Bravyi and Hastings, "Homological Product
   Codes", STOC 2014, DOI 10.1145/2591796.2591870, develop the homological
   product construction for CSS codes.

### Updated epistemic status

- **EXACT_CERTIFICATE:** six Hermitian Clifford generators; 15
  \(\mathfrak{so}(6)\) bivectors; five coordinate phase observables; 32
  explicitly computed rank-2 joint sectors; logical Pauli pair commuting
  with the Majorana generators and sector observables.
- **EXACT_TRANSPORT (logical pair only):** the existing PR #1522 isometry
  intertwines the selected source logical pair with the CSS antipodal pair.
- **OPEN:** explicit transport of all six Majorana generators as geometrically
  meaningful operators on the 192 physical edge qubits; locality and
  stabilizer/normalizer classification of those transported operators.
- **OPEN:** Fano orbit 12 and a bijection to the 900 DQI resources.
- **NOT CLAIMED:** a physical topological-superconductor realization or
  topological protection.


## Explicit transport of the six Majorana words to CSS Pauli operators (v0.4)

The previous OPEN item "transport of all six Majorana generators" can be sharpened
using the concrete five syndrome representatives already certified in PR #1522.
Let \(E_j\) be its five Z-type edge-Pauli representatives and \(S_j\) the
five selected X-check operators. They obey
\[
[E_i,E_j]=[S_i,S_j]=0,\qquad
E_iS_j=(-1)^{\delta_{ij}}S_jE_i.
\]
They also commute with the antipodal logical pair \(X_L,Z_L\). On the
64-dimensional isometry image, the source-coordinate dictionary is
\[
X_j\mapsto E_j,\quad Z_j\mapsto S_j
\quad (j=1,\ldots,5),\qquad
X_0\mapsto X_L,\quad Z_0\mapsto Z_L.
\]
For the standard Pauli convention \(Y=iXZ\), the image of \(Y_j\) is
\(iE_jS_j\) (and analogously on the logical coordinate).

The six Jordan–Wigner Clifford words used in the joint model are therefore
transported explicitly to six Pauli words on the 192 physical edge qubits.
The script records their complete X- and Z-supports and phase convention, and
checks the 15 pairwise symplectic products are all 1. It also checks that all
six commute with both physical CSS logical operators. Thus they preserve the
64-dimensional isometry image and realize the same Clifford algebra there.

This is stronger than an abstract 64D existence model: it is an explicit
Pauli intertwiner through the already-certified Q6-to-CSS isometry. It still
does **not** show geometric locality: the supports may be extended/nonlocal
in the cubical edge geometry. Nor does an algebraic Pauli realization imply
physical Majorana zero modes or topological protection.

### Important convention

The source tensor order is \((x_1,x_2,x_3,x_4,x_5,x_0)\), while the original
Q6 basis is \(|x_0,x_1,\ldots,x_5\rangle\). The transport script accounts
for this permutation explicitly. The source split remains the same
noncanonical \((v,\chi)=(e_0,x_0)\) split as PR #1522.

Updated status:
- **EXACT_PAULI_INTERTWINER:** six Majorana/Clifford generators are transported
  to explicit 192-edge Pauli operators preserving the 64D isometry image.
- **OPEN:** locality, support minimization, symmetry-canonical choice of
  \((v,\chi)\), and any physical topological-superconductor realization.
- **OPEN:** a Fano-orbit-12 interpretation and the 900-resource DQI map.


## Fermion-parity constraint and the five Q6 sector coordinates (v0.5)

For the exact dressing table used here, the three complex-mode parities multiply to
[
P_f=(i\gamma_1\gamma_2)(i\gamma_3\gamma_4)(i\gamma_5\gamma_6)
=i^3\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6
=-S_1S_2S_3S_4S_5.
]
The matrix audit checks this identity exactly (zero residual). Consequently,
the two total-parity eigenspaces each have dimension 32. Since
(S_j|y,b\rangle=(-1)^{y_j}|y,b\rangle), fixing total parity selects
exactly 16 of the 32 syndrome labels, with the two-dimensional logical
factor retained in each selected sector.

This is the correct way to reconcile the five-coordinate decomposition with
the standard Majorana parity constraint: **the five sector labels are not
five unconstrained physical fermion-parity degrees of freedom**. In a
fixed-total-parity sector, one parity relation removes one independent binary
label. The six Majorana generators themselves are parity-odd and exchange
the two total-parity eigenspaces; parity-even bilinears preserve a fixed
parity sector. This matches the standard Majorana zero-mode framework.

The dimension 32 per total-parity sector here includes an eightfold
multiplicity beyond the irreducible six-Majorana spinor. It must not be
misread as the Hilbert-space dimension of an isolated six-zero-mode system:
six zero modes have three complex modes and, after fixing total fermion
parity, a four-dimensional spinor/fusion space. Our extra multiplicity is
the Q6 syndrome/logical structure carried by the larger CSS isometry image.

**Status:** exact algebraic parity identity in this representation; no claim
that the five selected CSS X-checks are a physical superconducting island's
fermion-parity measurement.


The same transport script also forms all 15 products
\[
M_{ij}=\tfrac12\gamma_i\gamma_j,\qquad 1\leq i<j\leq6,
\]
as explicit physical Pauli words (including their phases and edge supports).
It checks that each product commutes with the total-parity operator. Thus
the full 15-dimensional \(\mathfrak{so}(6)\) bivector frame survives the
fixed-parity restriction, unlike the individual parity-odd generators.
This supplies an algebraic reason why the number 15 appears naturally in
the Q6/Majorana comparison: it is both \(\binom62\) and the number of
independent coordinate 2-planes of a six-dimensional frame. The identification
of these bivectors with the *specific cubical face planes* is still a separate
geometric claim and is not asserted here.


### Error-correction interpretation

The 64D image is the orthogonal sum of 32 nonzero-syndrome sectors, each carrying
the same one-qubit CSS fiber. The transported Majorana words preserve this
*chosen image* but generally move between its syndrome sectors. They are
therefore not six logical operators acting inside the zero-syndrome
\([[192,1,6]]\) code space, and the five selected checks are not fixed to
eigenvalue +1 throughout the image. Measuring the full syndrome would reveal
the sector label and destroy coherence across sectors, as already stated in
the original PR #1522 certificate. The exact Pauli intertwiner is an algebraic
representation on this 64D subspace, not a fault-tolerant encoded Majorana
qubit.


For the support/phase export the physical Pauli normal order is
\(X^{x}Z^{z}\). Since the source map reverses the order of the two syndrome
Paulis, the exact image is
\[
VY_jV^\dagger=iE_jS_j=-iS_jE_j,
\]
so the canonical \(X^{x}Z^{z}\) coefficient is \(-i\) (phase exponent 3
modulo 4), not \(+i\). The logical-coordinate convention is unchanged:
\(VY_0V^\dagger=iX_LZ_L\). The transport audit records this sign explicitly.


## The factor 15 as Q6 coordinate-plane orientations

With the Clifford frame indexed in the same chosen order as the Q6 source axes
\((x_1,x_2,x_3,x_4,x_5,x_0)\), the 15 bivectors are indexed by
\[
\{(i,j):1\leq i<j\leq6\}.
\]
The cubical six-cube also has exactly 15 coordinate-plane *orientation types*,
one for each unordered pair of axes; each orientation type has 16 translated
square faces. Thus there is an exact frame-relative bijection between the
15 Majorana bivector labels and the 15 Q6 coordinate-plane orientation labels.

This gives a meaningful algebraic interpretation of the factor 15 in
\(5\times12\times15\): it is the bivector/orientation count, not just
\(\binom62\) written numerically. But the bijection is relative to the
chosen ordered Clifford frame. It is not yet a proof that each transported
bivector acts on the corresponding geometric square cells, preserves their
incidence data, or is equivariant under the full cubical automorphism group.
In particular, it does not yet turn the 15 orientation types into a
canonical resource map for DQI.


## Parity-fixed Majorana encoding of the existing Q6 logical qubit (v0.6)

A second, more informative Clifford frame puts the six Majorana generators on
the three Q6 source coordinates \((x_4,x_5,x_0)\), leaving \(x_1,x_2,x_3\)
as spectator sector labels. In tensor order \((x_1,x_2,x_3,x_4,x_5,x_0)\)
use the standard Jordan–Wigner frame
\[
\begin{aligned}
\gamma_1&=X_4,&\gamma_2&=Y_4,\\
\gamma_3&=Z_4X_5,&\gamma_4&=Z_4Y_5,\\
\gamma_5&=Z_4Z_5X_0,&\gamma_6&=Z_4Z_5Y_0.
\end{aligned}
\]
It satisfies the six-generator Clifford relations and has total parity
\[
P_f=i^3\gamma_1\cdots\gamma_6=-Z_4Z_5Z_0.
\]
Fixing \(P_f=+1\) leaves a 32-dimensional subspace. Four independent
sector labels \((x_1,x_2,x_3,x_4)\) give 16 joint sectors, and the script
computes each joint projector explicitly: every sector has rank 2.

The four-Majorana block \((\gamma_3,\gamma_4,\gamma_5,\gamma_6)\) has
parity \((i\gamma_3\gamma_4)(i\gamma_5\gamma_6)=Z_5Z_0\). In each fixed
\(x_4\) sector, total parity fixes this block parity, so it carries one
two-dimensional Majorana qubit. Its Pauli pair is
\[
X_M=i\gamma_4\gamma_5=-X_5X_0,\qquad
Z_M=i\gamma_5\gamma_6=-Z_0.
\]
They anticommute, square to the identity, and commute with total parity and
the four sector observables \(Z_1,Z_2,Z_3,Z_4\).

Now use the exact PR #1522 isometry dictionary:
\[
X_j\mapsto E_j,\quad Z_j\mapsto S_j\ (j=1,\ldots,5),\qquad
X_0\mapsto X_L,\quad Z_0\mapsto Z_L.
\]
The encoded Majorana logical pair and total parity become
\[
X_M\mapsto -E_5X_L,\qquad
Z_M\mapsto -Z_L,\qquad
P_f\mapsto -S_4S_5Z_L.
\]
The code audit exports the six full 192-edge Pauli supports, checks their
15 pairwise anticommutations and their anticommutation with total parity,
then verifies that the two even bilinears form an anticommuting logical pair
which preserves parity and the four sector labels.

This is the stronger connection to the previously found Q6 logical qubit:
**the CSS logical (X_L) is dressed by the fifth syndrome representative
(E_5) to become a parity-even Majorana bilinear.** The logical qubit is no
longer merely a spectator factor in this alternative frame.

### Exact scope and caveats

- **EXACT_PARITY_FIXED_INTERTWINER:** the parity-fixed 32D subspace decomposes
  into 16 rank-two sectors, each carrying the same Majorana-bilinear logical
  qubit; its Pauli pair is explicitly transported to the 192-edge CSS image.
- The fifth syndrome coordinate is no longer an independent sector label
  after imposing the parity relation; there are four free sector bits.
  Therefore the raw five-syndrome factor in \(5\times12\times15\) must
  not be interpreted as five independent physical Majorana occupation bits.
- The 32D subspace is still inside the 64D syndrome-sector image, not the
  zero-syndrome CSS code space. Full syndrome measurement destroys coherence
  between sectors. Fault tolerance and coherent preparation/readout remain
  open.
- The source splitting and selected fifth syndrome representative are the
  explicit, noncanonical choices of PR #1522. Locality and physical
  topological-superconductor realization are not established.


The new \((X_M,Z_M)\) pair is a **sector-fiber logical qubit** in the
parity-fixed 32D subspace, not a second protected logical qubit of the
\([[192,1,6]]\) stabilizer code. In particular \(X_M=-E_5X_L\) changes
the fifth syndrome while flipping the original CSS logical X, so it is not
in the normalizer of all five selected X checks. It preserves the four
chosen sector labels and the combined parity \(-S_4S_5Z_L\). This is
precisely why it acts as a Pauli X on each two-dimensional parity-fixed
fiber without contradicting the original CSS code's single protected
logical qubit.


The literature distinguishes a Majorana *operator* from a physical Majorana
*zero mode*: in addition to self-adjointness, \(\gamma^2=1\), and the
Clifford anticommutators, a zero-mode operator must commute with the physical
Hamiltonian and be spatially localized/protected by a gap. No Hamiltonian,
spatial localization, gap, or braiding protocol is constructed here. The
four-Majorana fixed-parity qubit algebra is standard; the new result is its
explicit realization as a sector-fiber inside the Q6-to-CSS isometry image.
For \(2n\) physical zero modes, fixing total fermion parity reduces the
idealized degeneracy from \(2^n\) to \(2^{n-1}\); four modes are the
smallest fixed-parity block encoding one qubit, while six modes leave a
four-dimensional spinor/fusion space before additional Q6 multiplicities.
