# Dossier 23 — Supplement C: Hodge-compatible singlet-pair stabilizer code

**Parent:** PR #2017, observer SO(3) action on the existing six Q6 Majoranas.  
**Status:** exact finite-dimensional representation and 192-qubit Pauli-stabilizer audit; exact distance OPEN.

## 1. The pairing convention matters

There are two distinct complex structures in the earlier work. The SU(3) audit in PR #2013 used adjacent pairs \((\gamma_1,\gamma_2),(\gamma_3,\gamma_4),(\gamma_5,\gamma_6)\). The Hodge intertwiner and observer rotations in PR #2015/#2017 instead use
\[
J_H\gamma_j=\gamma_{j+3},\qquad
J_H\gamma_{j+3}=-\gamma_j,
\]
and therefore the compatible modes are
\[
c_j=\frac{\gamma_j+i\gamma_{j+3}}2.
\]
These conventions must not be silently interchanged. The present supplement constructs the SU(3) associated with the Hodge-compatible pairing.

## 2. Fixed-parity no-go and the two singlets

In each fixed total-parity sector the observer representation is
\[
\mathcal H_{P_f=\pm1}\cong V_1\oplus V_0,
\]
with an irreducible spin-one triplet and one singlet. Hence no rank-two invariant subspace exists inside a single fixed-parity sector.

For the Hodge-compatible modes, define the three commuting Hermitian involutions
\[
K_j=i\gamma_j\gamma_{j+3},\qquad K_j^2=I.
\]
The Fock vacuum and filled state are the rank-one joint eigenspaces
\[
P_0=\prod_{j=1}^3\frac{I-K_j}{2},\qquad
P_3=\prod_{j=1}^3\frac{I+K_j}{2}.
\]
They are the \(N=0\) and \(N=3\) singlets of the Hodge-compatible SU(3). All eight traceless bilinears \(T_A=\frac12c^\dagger\lambda_Ac\) annihilate both, as do the three observer SO(3) generators.

The rank-two subspace
\[
\mathcal C_{\rm sing}=\operatorname{im}(P_0+P_3)
\]
is therefore invariant under SU(3), observer SO(3), and the Hodge Spin lift. The Hodge lift acts diagonally with phases
\[
U_H|_{N=0}=e^{-3\pi i/4},\qquad
U_H|_{N=3}=e^{+3\pi i/4},
\]
so the relative phase is \(-i\). The two states have opposite total fermion parity; this construction deliberately relaxes the fixed-parity condition.

## 3. Transport to the existing 192 physical qubits

The audit reuses the already-certified PR #2011 Majorana-to-CSS Pauli dictionary and the PR #1522 antipodal relative-CSS isometry. It does not choose a new Q6-to-CSS map.

The 64-dimensional isometry image is stabilized by the 57 unselected X checks and all 129 independent Z-face checks. Fixing the three spectator source labels \(x_1=x_2=x_3=0\) adds three selected X checks. The Hodge-compatible singlet pair is selected by
\[
K_1K_2=+I,\qquad K_2K_3=+I.
\]
Their physical Pauli images provide two further commuting stabilizers. The complete independent rank is
\[
57+129+3+2=191,
\]
so the common eigenspace has dimension two on the 192 physical qubits.

The physical Hodge-pair stabilizer supports are:
- \(K_1K_2\): X support 10, Z support 6 (a mixed Pauli);
- \(K_2K_3\): X support 0, Z support 9 (pure Z).

The code is provably not CSS in this physical Pauli frame. The pure-X stabilizer rank is 60 and the pure-Z rank is 130. The X and Z components of the remaining mixed generator are each independent of their respective pure subgroups, so these ranks sum to 190, strictly below the full stabilizer rank 191. No change of stabilizer generators can split the mixed generator into pure X and pure Z factors within this Pauli frame.

A logical pair is
\[
\boxed{\overline Z=K_1=i\gamma_1\gamma_4,\qquad
\overline X=i\gamma_1\gamma_2\gamma_3.}
\]
The audit verifies that both commute with all 191 stabilizers and anticommute with one another. Their physical Pauli weights are 11 and 6 respectively, giving the rigorous upper bound
\[
1\le d_{\rm new}\le 6.
\]
The exact distance is OPEN; the upper bound is not a distance certification.

## 4. Epistemic status

| Claim | Status |
|---|---|
| Hodge-compatible SU(3) singlet projectors have rank one each | EXACT |
| Both singlets are annihilated by all eight SU(3) generators | EXACT |
| Both singlets are annihilated by observer SO(3) | EXACT |
| Their span is preserved by the Hodge Spin lift | EXACT |
| No rank-two invariant subspace exists within one fixed-parity sector | PROVED |
| 192-qubit stabilizer rank is 191 | EXACT |
| Logical Pauli pair and anticommutation | EXACT |
| Code is CSS in the displayed physical Pauli frame | FALSE, exact rank obstruction |
| Distance | OPEN, with upper bound 6 |
| Fault tolerance / locality / hardware implementation | OPEN |
| Fano/Singer and BBGN compatibility | OPEN |

This is an alternative symmetry-adapted encoding of the existing Q6 degrees of freedom, not a rediscovery of the original logical qubit. No topological protection or hardware implementation is claimed.

## 5. Reproducibility

\`\`\`bash
python scripts/audit_q6_singlet_pair_code.py
python -m unittest tests.test_q6_singlet_pair_code -v
\`\`\`
