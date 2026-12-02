# Q6–PSU intertwiner audit: exact orbit result and full-space obstruction

**Status:** selected six-state permutation intertwiner PROVED; full Q6-to-PSU operator intertwiner NOT ESTABLISHED and, for the currently declared full spaces, ruled out by dimension.

## 1. Objects that must not be conflated

There are two distinct involutions.

On the Q6 vertex set,
\[
J(v)=v\oplus(1,1,1,1,1,1).
\]
It moves each vertex to its antipode. Its induced signed action on oriented k-cells is \((-1)^k\) times the complemented cell.

On the PSU double cover,
\[
\tau(v,+)=(v,-),\qquad \tau(v,-)=(v,+).
\]
It exchanges the sheet label while leaving the base vertex unchanged. In the rank-two fibre model the exchange is composed with the specified complex-linear SU(2)-equivariant map between the defining and conjugate fibres.

These are not the same map on the same space. Equality of their matrices is meaningful only after an explicitly defined identification of spaces.

## 2. What is exactly intertwined

On the selected six-state Q6 orbit
\[
000111,\ 001110,\ 011100,\ 111000,\ 110001,\ 100011,
\]
the antipodal permutation is
\[
(0\ 3)(1\ 4)(2\ 5),
\]
which is exactly the half-turn \(r^3\) in the D6 orbit representation.

Under the explicit channel map
\[
\Phi:\mathbb C^6\to\mathbb C^2_{\rm sheet}\otimes\mathbb C^3_{\rm mode},
\]
the half-turn becomes
\[
\Phi J_{\mathcal O}\Phi^{-1}=\sigma_x\otimes I_3.
\]
This is an exact permutation/unitary intertwiner on the six-dimensional orbit representation. It verifies the involution correspondence, not an operator correspondence for a physical PSU model.

## 3. Full-space dimension obstruction

The currently declared spaces have dimensions:

| Space | Dimension |
|---|---:|
| Q6 vertex space \(C^0(Q_6)\) | 64 |
| Full Q6 cubical cochain space \(\bigoplus_{k=0}^6 C^k(Q_6)\) | 729 |
| PSU scalar double cover \(\ell^2(V)\oplus\ell^2(V)\) | 128 |
| PSU rank-two fibre on two sheets | 256 |

A unitary intertwiner between finite-dimensional Hilbert spaces must preserve dimension. Therefore there is no unitary equivalence between the full 729-dimensional Q6 cochain Hodge–Dirac space and either of the presently specified full PSU two-sheet spaces. Nor is there a unitary map from the 64-dimensional Q6 vertex space onto the 128-dimensional scalar double cover.

This is not a no-go theorem for every possible restricted or enlarged construction. It is an obstruction to the full-space identification as currently defined.

## 4. Operator-level conditions still required

For a genuine restricted intertwiner one must provide:
1. a subspace \(\mathcal K\) of the Q6 cochain or vertex space and a subspace \(\mathcal L\) of the PSU Hilbert space, with equal dimension;
2. proofs that these are reducing subspaces for the respective operators (in finite dimensions, invariant under both the operator and its adjoint);
3. an explicit unitary \(U:\mathcal K\to\mathcal L\);
4. exact residual checks for both
   \[
   UJ_{Q_6}=\tau_{PSU}U,
   \qquad
   UD_{Q_6}=D_{PSU}U;
   \]
5. matching inner products, edge weights, fibre maps, and operator domains.

For the two-sheet block Dirac implementation, the deck exchange commutes with the assembled operator only under additional block conditions. For the plain swap \(\tau=\begin{psmallmatrix}0&I\\I&0\end{psmallmatrix}\) and
\[
H=\begin{pmatrix}A&gW\\gW^*&B\end{pmatrix},
\]
one needs \(A=B\) and \(W=W^*\) (for real g) for \([H,\tau]=0\). In the fibre-conjugate construction the appropriate exchange is not necessarily the plain swap; its covariance must be checked using the actual fibre intertwiner and edge transporter, as specified in the companion repository's Pellis B document.

## 5. Reproducible audit

Run:
\[
\texttt{python audits/rgs\_ideal\_q6\_psu\_intertwiner.py}
\]
and
\[
\texttt{python -m pytest tests/test\_rgs\_ideal\_q6\_psu\_intertwiner.py -q}.
\]

The script checks the selected-orbit antipode/half-turn equality, its channel sheet-exchange form, the exact Q6 cell counts, and the full-space dimensions. It does not claim that a physical PSU operator has been imported into the Q6 repository.

## 6. Evidence ledger

| Claim | Status |
|---|---|
| Q6 antipode equals D6 half-turn on the selected six-state orbit | PROVED |
| Under \(\Phi\), this is \(\sigma_x\otimes I_3\) | PROVED |
| Full Q6 cochain space has dimension 729 | EXACT |
| PSU scalar double cover has dimension 128 | EXACT under declared model |
| PSU rank-two fibre double cover has dimension 256 | EXACT under declared model |
| Full-space unitary intertwiner between these declared spaces | IMPOSSIBLE by dimension |
| Restricted operator intertwiner on matched reducing subspaces | OPEN |
| Physical identification with PSU/Anti-Twin dynamics | OPEN |

**Conclusion:** the symmetry-level correspondence is real and exact on the six-state orbit. The stronger full operator intertwiner has not been verified; the naive full-space version is ruled out by dimension. The next valid route is a precisely specified pair of equal-dimensional reducing subspaces, not a relabelling of the existing spaces.
