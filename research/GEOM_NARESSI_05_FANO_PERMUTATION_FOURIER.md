# GEOM-NARESSI-05 — Real Fano permutation module and the Singer Fourier splitting

## 1. Purpose

GEOM-NARESSI-04 rules out a faithful realization of the full Fano group in the rank-two abelian structure group SO(2). The next question is whether the seven-point Fano permutation module contains a canonical two-dimensional real representation that could serve as the Cartan stalk.

The answer is precise: the Singer subgroup has three real two-dimensional Fourier sectors, but none is invariant under the full Fano group. The full group acts irreducibly on the six-dimensional augmentation subspace.

## 2. The real permutation module

Let P be the seven nonzero vectors of F_2^3 and let
\[
M=\mathbb R[P]\cong\mathbb R^7.
\]
The natural permutation representation of G=GL(3,F_2) preserves the constant vector
\[
\mathbf 1=(1,1,1,1,1,1,1)
\]
and its orthogonal complement
\[
M_0=\{x\in\mathbb R^7:\sum_{p\in P}x_p=0\},
\qquad \dim M_0=6.
\]
Thus M=R·1 ⊕ M_0.

## 3. Restriction to the Singer cycle

Choose the Singer generator S from GEOM-NARESSI-03 and order the seven points by
\[
p_j=S^j e_1,\qquad j\in\mathbb Z/7.
\]
On this ordered basis, S acts as a 7-cycle. Its complex eigenvalues are
\[
1,\zeta,\zeta^2,\ldots,\zeta^6,
\qquad \zeta=e^{2\pi i/7}.
\]
Over the reals this gives
\[
M=\mathbb R\mathbf1\oplus W_1\oplus W_2\oplus W_3,
\]
where
\[
W_m=\operatorname{span}_{\mathbb R}
\left\{
(\cos(2\pi mj/7))_{j=0}^6,
(\sin(2\pi mj/7))_{j=0}^6
\right\},\quad m=1,2,3.
\]
Each W_m is a real two-dimensional irreducible representation of C7. This is the exact origin of three possible rank-two Fourier sectors.

## 4. Why none is a full Fano subrepresentation

The action of G on the seven nonzero vectors is 2-transitive: given any two ordered pairs of distinct nonzero vectors, each pair is linearly independent over F2, and an invertible linear map sends one ordered basis pair to the other.

For a 2-transitive finite permutation group, the complex permutation character has inner product with itself equal to the number of orbits on ordered pairs, namely 2. The trivial representation occurs once. Hence the six-dimensional augmentation representation is irreducible over C, and therefore has no nonzero proper G-invariant real subspace.

In particular, no W_m is invariant under all of G. The three Fourier planes are Singer-invariant only. A two-dimensional Cartan stalk can therefore be selected from the Singer restriction, but not as a canonical G-invariant subrepresentation of the full seven-point permutation module.

This is not a failure of the Fano model: it identifies exactly where symmetry is reduced from G to C7.

## 5. Consequence for the B7 bridge

The B7 BGTD connection is rank two and its C7-invariant edge fit is numerically gauge-equivalent to the BGTD graph connection on the 14-vertex/21-edge dual graph. GEOM-NARESSI-05 shows that a candidate map from the Fano permutation module to a rank-two stalk must choose one of W_1,W_2,W_3 (or add extra structure selecting one). No such choice is invariant under the full Fano group.

A legitimate bridge must therefore specify:
1. which Singer Fourier sector is selected;
2. what additional geometric datum selects it;
3. how the selection transforms under the point stabilizer or the full G action;
4. how the resulting rank-two maps intertwine the B7 edge transports and the weighted BGTD coboundaries.

No sector is identified with the BGTD stalk merely because both have real dimension two.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** the 2-transitive Fano point action, the Singer 7-cycle, the factorization of the permutation representation into one trivial and three real two-dimensional C7 sectors.
- **PROVED:** the six-dimensional augmentation representation is irreducible for the full Fano group; no two-dimensional full-G-invariant subspace exists in this module.
- **NUMERIC (prior B7 dossier):** C7-invariant SO(2) inverse fit and edgewise gauge intertwining with BGTD on the dual graph.
- **OPEN:** a canonical choice of Fourier sector, an equivariant Fano-to-Cartan map, and compatibility with the full weighted BGTD sheaf and BBGN torsion.

## 7. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_05_fano_permutation_fourier.py
\`\`\`
The audit enumerates GL(3,F2), checks 2-transitivity and the Singer orbit, and verifies the exact characteristic polynomial and cyclotomic factorization of the 7-cycle permutation matrix.
