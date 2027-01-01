# GEOM-NARESSI-28 — symmetry-controlled punctures and logical holonomy

## Purpose

GEOM-NARESSI-27 proved that the unpunctured parity-preserving logical
complex has no nontrivial flat scalar Z2 character. This dossier asks
whether removing a defect core, identically in both basis-state fibres
of the logical SU(2)23 doublet, creates a controlled nontrivial
holonomy.

We retain the fixed active occupations 010 and 001 and the spectator
coordinates (x1,x2,x3). Each logical basis state carries a spectator
cube Q3.

## One paired puncture: exact construction

In each of the two logical spectator cubes, remove the same square
2-cell
\[
F_3^- = \{(x_1,x_2,x_3):x_3=0\},
\]
while retaining its four boundary edges. The puncture is therefore a
missing 2-cell, not a deleted graph edge. The two copies are punctured
identically, so the construction is invariant under the operation
exchanging the two logical basis fibres.

For one copy, the 1-skeleton has
\[
(V,E)=(8,12),\qquad \beta_1(Q_3^{(1)})=12-8+1=5.
\]
The five retained square boundaries have rank four over F2 (the six
oriented cube faces have one total boundary relation, and the five
remaining faces are independent). Thus
\[
\dim H_1(Q_3\setminus F_3^-;\mathbb F_2)=5-4=1.
\]
Equivalently, the puncture boundary is now a nontrivial homology class.

The exact audit constructs a 1-cochain alpha with zero evaluation on
each retained square boundary and evaluation one on the puncture
boundary. It therefore defines a flat scalar Z2 connection on the
punctured complex with Wilson sign
\[
W(F_3^-)=-1.
\]
Its cohomology class is invariant under the stabilizer S2 which swaps
x1 and x2 and fixes x3. The same construction in both logical fibres
gives
\[
\boxed{U_{\rm log}=\operatorname{diag}(-1,-1)=-I_2.}
\]
This is a nontrivial central holonomy on the two-dimensional Hilbert
fibre and it commutes with the SU(2)23 action.

**Important physical distinction:** -I2 is a global phase on an
isolated qubit. Its conjugation action on every logical observable is
trivial:
\[
U_{\rm log}X_MU_{\rm log}^{-1}=X_M,\qquad
U_{\rm log}Z_MU_{\rm log}^{-1}=Z_M.
\]
Thus this construction gives a nontrivial scalar bundle holonomy, but
not a nontrivial projective single-qubit gate. It could be observable
only relative to another coherent sector/reference, with a specified
interferometric protocol.

## Fano/cubical symmetry audit

There is a necessary limitation. The automorphism group of the
spectator cube graph is the hyperoctahedral group
\[
B_3=(\mathbb Z_2)^3\rtimes S_3.
\]
The linear transformations in GL(3,2) that preserve the Hamming
adjacency of Q3 are only coordinate permutations, namely the S3
subgroup: a linear graph automorphism must send each weight-one vector
to another weight-one vector, so its matrix is a permutation matrix.
Consequently the full Fano group GL(3,2) is not an automorphism group
of this cubical spectator graph. A claim of full GL(3,2) covariance
would silently change the adjacency structure.

We tested the maximal coordinate-permutation subgroup S3 separately.
The S3 orbit of the chosen x3=0 puncture consists of all three square
faces xi=0. Removing that orbit leaves three square 2-cells. The exact
ranks are
\[
\beta_1(Q_3^{(1)})=5,\qquad \operatorname{rank}d_2=3,
\qquad \dim H_1=2.
\]
However, an exhaustive F2 quotient calculation shows that the S3-fixed
subspace of H1 has no nonzero class. Thus the full coordinate-permutation
symmetry preserves the punctured complex but does not preserve any
nontrivial scalar Z2 character. The single-puncture construction
preserves a smaller S2 stabilizer and carries a nonzero invariant class.

This gives a precise trade-off:
- identical punctures in the two logical fibres preserve the logical
  doublet exchange and yield -I2;
- one puncture preserves only its S2 spectator-axis stabilizer;
- the full cubical S3 permutation symmetry admits no nonzero invariant
  scalar class for the tested orbit puncture;
- full GL(3,2) Fano covariance is not defined as a cubical graph
  symmetry without a new, explicitly specified transport graph.

## Relation to SU(2) and the no-go for a noncentral equivariant gate

If the logical doublet is the irreducible defining representation of
SU(2)23 and a holonomy commutes with the full SU(2) action, Schur's
lemma forces that holonomy to be scalar. For a Z2 generator, the
unitary scalar choices are +I2 and -I2. The puncture above realizes
the latter. Therefore a noncentral projective logical gate cannot be
obtained while retaining exact commutation with the full irreducible
SU(2)23 action. To obtain a nontrivial projective gate, one must
explicitly relax at least one of: full SU(2) equivariance, scalar
Z2 transport, or the irreducible-doublet assumption.

## Reproducible certificate

Run:
- `python scripts/audit_geom_naressi_28_punctured_logical_holonomy.py`
- `python -m unittest tests.test_geom_naressi_28_punctured_logical_holonomy -v`

The script uses exhaustive finite enumeration and exact arithmetic over
F2; it constructs the puncture cocycle, checks its Wilson exponent,
checks invariance under the S2 stabilizer modulo vertex gauge, computes
the punctured boundary ranks, and enumerates S3-fixed cohomology classes
for the full orbit puncture.

## Epistemic status

- **EXACT_CERTIFICATE:** one paired puncture gives dim H1=1 per logical
  fibre, a nonzero puncture Wilson class, and U_log=-I2.
- **EXACT_CERTIFICATE:** the full S3 orbit puncture has dim H1=2 but
  no nonzero S3-invariant scalar class.
- **PROVED:** -I2 is central and induces the identity by conjugation on
  all logical observables; Schur's lemma excludes noncentral holonomy
  commuting with irreducible SU(2)23.
- **OPEN:** physical realization and energetic stability of the defect
  core; a canonical identification of the spectator S3 with a Fano
  subgroup in the full model; full GL(3,2)-equivariant transport;
  an interferometric protocol making the central phase observable;
  any noncentral projective logical gate after symmetry relaxation.

This dossier does not claim a physical Majorana braid or a protected
logical gate. It identifies exactly what a parity-compatible puncture
can and cannot achieve in the scalar Z2 model.
