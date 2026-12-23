# Fano–Pauli–GAP bridge for Q6

## Main identification

Let \\(V=\\mathbb F_2^3\\). Its seven nonzero vectors are the points of
\\(PG(2,2)\\), and its lines are \\(\\{a,b,a+b\\}\\).

On \\(\\mathcal H_3=(\\mathbb C^2)^{\\otimes3}\\), define
\\(P_x=Z^{x_1}\\otimes Z^{x_2}\\otimes Z^{x_3}\\). For
\\(A\\in GL(3,2)\\), let \\(U_A|z\\rangle=|Az\\rangle\\). Then

\\[
U_A P_x U_A^{-1}=P_{A^{-T}x}.
\\]

Thus \\(GL(3,2)\\) acts on the seven nonidentity Fano-labelled Pauli-Z
operators by the contragredient action, preserving the seven Fano lines.
For two independent factors, the 64 diagonal Pauli characters on
\\(\\mathcal H_6=\\mathbb C^{64}\\) are labelled by
\\(V\\oplus V\\). Their \\(GL(3,2)\\times GL(3,2)\\) permutation action has
orbits \\(1+7+7+49\\).

The permutation matrices of this action, reduced modulo 2, are precisely
the type of permutation module \\(R64=\\mathbb F_2[X]\\) studied in
Q6-REP-001. This is the representation-theoretic bridge between the
Hilbert operator model and the GAP module audit.

## Why the 36-dimensional tensor block appears

Let \\(M_7\\) be the permutation module on the seven nonzero vectors of
\\(V\\), and let \\(A_6=\\ker(\\varepsilon)\\) be its augmentation
submodule, where \\(\\varepsilon\\) sums the seven coordinates. Over
\\(\\mathbb F_2\\), the constant vector has augmentation \\(7=1\\), so

\\[
M_7=\\mathbf1\\oplus A_6.
\\]

The 49-point mixed orbit is the product action, hence its permutation
module is \\(M_{7,L}\\otimes M_{7,R}\\). Therefore

\\[
(\\mathbf1\\oplus A_{6,L})\\otimes
(\\mathbf1\\oplus A_{6,R})
=
\\mathbf1\\oplus A_{6,L}\\oplus A_{6,R}
\\oplus(A_{6,L}\\otimes A_{6,R}),
\\]

with dimensions \\(1+6+6+36=49\\).

Combining the four orbits gives

\\[
R64\\cong\\mathbf1^{\\oplus4}
\\oplus A_{6,L}^{\\oplus2}
\\oplus A_{6,R}^{\\oplus2}
\\oplus(A_{6,L}\\otimes A_{6,R}),
\\]

and therefore the quotient by orbit constants has profile
\\(6+6+6+6+36=60\\). This explains the previously observed GAP
decomposition and the 36-dimensional tensor block.

## Composition factors and tensor identification

The recorded GAP/MeatAxe audit gives the four 6-dimensional augmentation
blocks composition factors of dimension 3: each left/right augmentation
module has one natural and one contragredient 3-dimensional factor.
The 36-dimensional block has four pairwise non-isomorphic, absolutely
irreducible 9-dimensional composition factors.

The tensor audit compared those four 9-dimensional factors against

\\[
T_L\\otimes T_R,\\quad
T_L\\otimes T_R^*,\\quad
T_L^*\\otimes T_R,\\quad
T_L^*\\otimes T_R^*.
\\]

The reported Hom-dimension matrix (rows = four 9D factors, columns =
candidates in the displayed order) is

\\[
\\begin{pmatrix}
0&0&0&1\\
0&1&0&0\\
0&0&1&0\\
1&0&0&0
\\end{pmatrix}.
\\]

The corresponding rank/isomorphism checks are
`[[1,4,9,true],[2,2,9,true],[3,3,9,true],[4,1,9,true]]`.
Thus the four 9D factors are identified, in order, as

- factor 1: \\(T_L^*\\otimes T_R^*\\);
- factor 2: \\(T_L\\otimes T_R^*\\);
- factor 3: \\(T_L^*\\otimes T_R\\);
- factor 4: \\(T_L\\otimes T_R\\).

This completes the natural/dual tensor identification at the level of the
recorded GAP computation. It does not imply that the 36D module is
semisimple: these are its composition factors, not a direct-sum
decomposition.

## Reproduction

Run:

\\`\\`\\`bash
python3 scripts/audits/q6_fano_pauli_gap_bridge.py
\\`\\`\\`

The script independently enumerates \\(GL(3,2)\\), verifies its order 168,
checks Fano-line preservation, checks the Pauli conjugation identity,
and verifies the Q6 orbit and tensor-dimension profiles. It does not
rerun MeatAxe or the archived Hom-basis/isomorphism checks.

## Epistemic boundary

- **EXACT FINITE CHECKS:** Fano incidence, Pauli conjugation law, group
  order, Q6 orbit sizes, tensor-module dimension identity.
- **RECORDED GAP COMPUTATION:** composition factors, absolute
  irreducibility, natural/dual Hom identification of all four 9D factors,
  and the full-rank 36D tensor intertwiner.
- **OPEN:** a fully self-contained, pinned GAP/MeatAxe replay bundle with
  all module constructors and source checksums.
- **NOT CLAIMED:** a derivation of the Fano geometry from the classical
  Euclidean Tetraktys lattice, or a physical derivation from Vesica.
