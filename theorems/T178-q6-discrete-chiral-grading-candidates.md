# T178 — Q6 discrete Z2 grading candidates and triple-flip 3+3 splittings

**Status:** NUMERICALLY VERIFIED on the finite Q6 two-skeleton at refinement n=1. The signed Aut(Q6) representation and its group relations are exact integer constructions; Hodge covariance and eigenspace restrictions are numerical (residuals below 1e-13). Physical identification with Lorentzian chirality remains OPEN.

**Scope:** This record concerns the 192-dimensional oriented edge-cochain space of the Q6 two-skeleton. The edge Hodge operator is denoted H1. The signed antipodal pullback is denoted A1=-P, as in T173. These are different operators.

## 1. Finite setting

Let H1 be the generalized edge Hodge operator from the Q6 FEEC complex, self-adjoint in the edge mass M1. Its spectrum has 11 distinct eigenspaces, with total dimension 192. In particular,
- E_(12/7) has dimension 6 and is the exact/gradient sector d0(V1);
- E_(24/13) has dimension 15 and is coexact.

The full signed edge action of Aut(Q6)=Z2^6 ⋊ S6 is induced by the action on vertices together with the canonical orientation of each edge. For each generator g, the induced matrix R_g is a signed permutation matrix with entries in {-1,0,1}.

## 2. Exact signed group action and Hodge covariance

The 11 generators (six coordinate flips and five adjacent coordinate swaps) satisfy the full finite presentation:
- 51 Coxeter, involution, distant-commutation and flip-commutation relators;
- 30 wreath identities f_i s_j = s_j f_(s_j(i)).

All 81 matrix identities are verified by exact integer multiplication. Thus the selected edge lifts form a genuine representation of Aut(Q6), not a projective lift.

Numerically, every generator preserves M1 and commutes with H1:
- max relative Hodge commutator residual: approximately 3.3e-16;
- max relative mass-isometry residual: 0 at the reported floating-point precision;
- leakage from each of the 11 full H1 eigenspaces: below 4e-14.

This is a finite-complex equivariance result. It does not assert a continuum limit.

## 3. Central antipode: scalar grading, but no 3+3 split

The central element z=f_0 f_1 f_2 f_3 f_4 f_5 agrees exactly with the signed antipode helper A1=-P of T173. Its restriction is numerically scalar (+I or -I) on every one of the 11 full H1 eigenspaces.

On E_(12/7), dim=6, the action is -I with multiplicity 6. Therefore the central antipode is a genuine Z2 grading of the full edge eigenspace, but it does not split that six-dimensional space into two triplets.

## 4. Triple-flip involutions: a family of 3+3 candidates

For each three-element subset S of {0,1,2,3,4,5}, define
\[
\Gamma_S=\prod_{i\in S} f_i.
\]
Because the coordinate flips commute and are involutions, each Gamma_S is an exact involution in Aut(Q6), represented by an exact signed-permutation matrix.

The audit checks all 20 subsets S with |S|=3:
- every Gamma_S preserves all 11 full H1 eigenspaces numerically;
- on E_(12/7), every Gamma_S has eigenvalue multiplicities (3,3);
- Gamma_S squared is exactly the identity as an integer matrix.

The complementary subset S^c gives Gamma_(S^c)=z Gamma_S. Since z acts as -I on E_(12/7), the two complementary subsets exchange the + and - eigenspaces but define the same unoriented 3+3 partition. Consequently there are 20 oriented choices and 10 distinct unordered 3+3 partitions.

The S6 coordinate-permutation subgroup acts transitively on these ten partitions. The bare Q6 symmetry therefore supplies a family of candidate gradings, not a preferred left/right partition.

## 5. Relation to chirality and PSU–Anti-Twin

This result upgrades the earlier eigsh(k=6) observation: the old numerical basis split alone was not an operator-defined decomposition, whereas each Gamma_S is an explicit group element defining a 3+3 eigenspace split. However, the ten choices are symmetry-related and none is selected by Q6 alone.

No intertwiner to the Lorentzian
\[
C_{RL}=\gamma^5\otimes\tau_3
\]
has been constructed. The discrete triple-flip grading is not yet a physical left/right fermion chirality, nor does it establish a continuum fermion, anomaly, mass term, or PSU–Anti-Twin throat dynamics.

The next mathematical obligation is to determine whether the Vesica/two-sheet geometry or a variationally derived interface action selects one of the ten partitions, and then construct and test an intertwiner to C_RL. Until then the chirality identification remains OPEN.

## 6. Reproducibility

- Audit: `scripts/audit_q6_chiral_grading_candidates.py`
- Tests: `tests/test_q6_chiral_grading_candidates.py`
- T173 signed antipode helper: `scripts/q6_edge_antipode.py`
- T177 Hodge/energy audit: `scripts/audit_q6_feec_energy_excess_spectra.py`

Run:
```bash
python scripts/audit_q6_chiral_grading_candidates.py
python -m pytest -q tests/test_q6_chiral_grading_candidates.py
```
