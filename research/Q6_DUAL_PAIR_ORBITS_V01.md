# Q6 qubit dual-pair orbits under GL(3,2)_L x GL(3,2)_R (v0.1)

**Purpose.** Refine the exact qubit factor from `Q6_LOGICAL_QUBIT_EXTRACTION_V01` by classifying all dual pairs that generate its Pauli algebra under the natural product action.

## 1. Action and admissibility

Write (Q_6=T_L\oplus T_R), with each (T_i=\mathbb F_2^3). A qubit-generating pair is
\[
(v,\chi)=((v_L,v_R),(\chi_L,\chi_R))
\]
with
\[
\chi_L(v_L)+\chi_R(v_R)=1.
\]
The product group acts by
\[
(A,B)\cdot(v_L,v_R,\chi_L,\chi_R)
=(Av_L,Bv_R,\chi_LA^{-1},\chi_RB^{-1}).
\]
The inverse action on covectors is essential: vectors and dual vectors transform contragrediently.

## 2. Five local pair orbits

For one factor (T=\mathbb F_2^3), the pair ((v,\chi)\in T\times T^*) has five orbits:

| Type | Invariant condition | Size |
|---|---|---:|
| A | (v=0,\chi=0) | 1 |
| B | (v\ne0,\chi=0) | 7 |
| C | (v=0,\chi\ne0) | 7 |
| D | (v\ne0,\chi\ne0,\chi(v)=0) | 21 |
| E | (v\ne0,\chi\ne0,\chi(v)=1) | 28 |

These are complete: their sizes sum to (64=|T\times T^*|). The GL(3,2) action is transitive on each class; the finite audit enumerates all 168 invertible matrices and constructs each orbit.

## 3. Eight global orbits of admissible pairs

Since the total pairing is one, exactly one local factor is of type E; the other is one of A–D. The eight product orbits are:

| Orbit | Size | Translation-vector stratum |
|---|---:|---|
| (E,A) | 28 | (7_L) |
| (E,B) | 196 | (49) |
| (E,C) | 196 | (7_L) |
| (E,D) | 588 | (49) |
| (A,E) | 28 | (7_R) |
| (B,E) | 196 | (49) |
| (C,E) | 196 | (7_R) |
| (D,E) | 588 | (49) |

The sum is (28+196+196+588+28+196+196+588=2016), exactly the number of admissible global pairs. The audit independently enumerates all 64^2 pairs and checks that these eight disjoint orbits cover the admissible set.

## 4. Correct relation to the (1+7_L+7_R+49) partition

The existing vertex partition is defined by the translation vector (v=(v_L,v_R)):
- origin: (v_L=v_R=0);
- (7_L): (v_L\ne0,v_R=0);
- (7_R): (v_L=0,v_R\ne0);
- (49): both components nonzero.

It classifies (v), not the dual covector (chi). Consequently:
- the strictly aligned orbit (E,A) has 28 pairs with (v\in7_L) and (chi) supported only on L;
- (E,C) has another 196 pairs with (v\in7_L), but (chi_R\ne0);
- the right-hand analogues are (A,E) and (C,E);
- the remaining four orbits have (v\in49).

Aggregating by the vertex stratum of (v), there are 224 admissible pairs over (7_L), 224 over (7_R), and 1568 over (49). No admissible pair has (v=0).

**Therefore the partition does not select a unique qubit-generating pair.** It does identify whether the translation direction is left-supported, right-supported, or mixed. The smaller orbits (E,A) and (A,E) are the fully aligned left/right subclasses, not the entirety of the 7 sectors. This distinction prevents an overclaim.

## 5. A minimal-locality selection principle (conditional)

The group action alone leaves eight orbits. To refine them without choosing a representative by hand, declare the following structural criterion:

\[
S(v,\chi)=\#\{i\in\{L,R\}:v_i\ne0\}
          +\#\{i\in\{L,R\}:\chi_i\ne0\}.
\]

Minimize the total number of active factor blocks. The eight orbit scores are:

| Orbit | Active blocks in (v) | Active blocks in (\chi) | (S) |
|---|---:|---:|---:|
| (E,A) | 1 | 1 | **2** |
| (E,B) | 2 | 1 | 3 |
| (E,C) | 1 | 2 | 3 |
| (E,D) | 2 | 2 | 4 |
| (A,E) | 1 | 1 | **2** |
| (B,E) | 2 | 1 | 3 |
| (C,E) | 1 | 2 | 3 |
| (D,E) | 2 | 2 | 4 |

Thus the minimum is attained exactly by ((E,A)) and ((A,E)). This is a mathematically explicit **conditional selection rule**: if the qubit-generating translation and character are required to be maximally localized across the two named factors, the qubit lies entirely in one factor. The two solutions are exchanged by (L\leftrightarrow R); the rule does not select a unique side. Selecting one branch would require an additional symmetry-breaking datum (for example, a specified interface or boundary condition), which is not supplied by Q6 itself.

This criterion is a declared locality/sparsity principle, not a theorem that nature must minimize support. It narrows eight symmetry classes to a mirror pair without an arbitrary representative choice, but physical justification remains **CONDITIONAL / OPEN**.

## 6. Reproducibility

Run:
`python scripts/audit_q6_dual_pair_orbits.py`
`pytest -q tests/test_q6_dual_pair_orbits.py`

The audit constructs GL(3,2), its inverses, all five local orbits, all eight global orbits, and checks exact coverage of the 2016 admissible pairs. The test file is included; repository CI/pytest is not claimed as executed here.

## 7. Epistemic status

- **PROVED by finite classification:** five local GL(3,2) pair orbits and eight global product-group orbits.
- **EXACT finite certificate encoded:** 168 group elements, 2016 admissible global pairs, disjoint orbit coverage.
- **PROVED:** the vertex partition classifies (v), not (chi).
- **CONDITIONAL:** under the explicit minimum-factor-support criterion, exactly the two mirror orbits (E,A) and (A,E) are selected.
- **OPEN:** whether a physical/dynamical principle justifies this locality criterion and, if so, breaks the L/R exchange to select one branch.
- **NOT CLAIMED:** a unique symmetry-selected physical qubit, photon-ion mapping, or experimental realization.
