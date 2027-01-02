# GEOM-NARESSI-39 — Pappus defect and operatorial closure residual

**Status:** mixed: PROVED / EXACT_CERTIFICATE / NUMERIC / OPEN  
**Scope:** compare the exact noncommutative Pappus obstruction with the independently computed B7 operator-covariance residual, without identifying them prematurely.

## 1. Purpose and epistemic boundary

This dossier records two defects that may be structurally related but are not yet proved to be the same invariant.

1. The **Pappus commutator defect** in a projective plane coordinatized by a division ring is
   \[
   \Delta_P(a,b)=ab-ba.
   \]
2. The **operatorial covariance defect** in GEOM-NARESSI-38 is the real-matrix residual
   \[
   E(\theta)=S(\theta+\pi)H(\theta)S(\theta+\pi)^T-H(\theta+\pi),
   \]
   where \(H\) is the symmetrized 88-dimensional B7 Cartan/sheaf operator and \(S\) is the coframe lift built from embedded stalk frames and the ambient half-turn.

Equal numerical residual norms do not establish an algebraic identity with \(\Delta_P\).

## 2. Exact Pappus calculation over a division ring

Use the right-column point / left-row line convention. Choose
\[
 A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad B_3=(1,1,1).
\]
The three initial lines are
\[
 A_1B_3=[0,1,-1],\quad A_2B_3=[1,0,-1],\quad A_3B_3=[1,-1,0].
\]
For parameters \(a,b\) in a division ring, choose
\[
 C_2=(a,1,1)\in A_1B_3,\qquad C_1=(1,b,1)\in A_2B_3,
\]
with all incidences nondegenerate. Direct intersections give
\[
 B_1=(ab,b,1),\qquad B_2=(a,ba,1),
\]
and then
\[
 C_3=A_1B_2\cap A_2B_1=(ab,ba,1).
\]
Since \(A_3B_3\) has equation \(x-y=0\), the final Pappus incidence is equivalent to
\[
 ab-ba=0.
\]
No factors are commuted in the intermediate calculations. This configuration closes exactly when the selected parameters commute. In the convention \(a\star b=ba\) used in GEOM-NARESSI-01E, the residual is \(ab-ba=b\star a-a\star b\).

For the quaternion witness \(a=i,b=j\), one has \(ij=k\), \(ji=-k\), and
\[
 \Delta_P(i,j)=2k\ne0.
\]
This is an exact counterexample to universal Pappus closure over noncommutative division rings. It does not say that every Pappus configuration in every noncommutative plane fails: the chosen parameters may commute, and degenerate configurations are excluded.

**Epistemic status:** PROVED for the displayed coordinate construction; EXACT_CERTIFICATE for the quaternion witness.

## 3. Recovered GEOM-NARESSI-38 source and reproducible output

The source is in repository `fabianleonaressi95/theorem`, branch `geom-naressi-24-unified-bridge`, within PR #2030 (draft/open/unmerged at the last retrieved state). The audit commit is:

- `955132eb3bb3f5d0fba983803b713b39ec76e0a6` — “Resolve GEOM-NARESSI-38 operator covariance by cellular degree”.

Source files at that commit:

- [audit script](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/scripts/audits/geom_naressi_38_b7_cartan_coframe_lift.py)
- [regression test](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/tests/test_geom_naressi_38_b7_cartan_coframe_lift.py)
- [source dossier](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/research/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.md)
- [successful Actions run #31](https://github.com/fabianleonaressi95/theorem/actions/runs/53297352109)

The code constructs \(H=\tfrac12(H_{raw}+H_{raw}^T)\), of dimension 88, with stalk decomposition
\[
 C_0\oplus C_1\oplus C_2,\qquad
 \dim(C_0,C_1,C_2)=(18,42,28).
\]
The slices are \([0:18]\), \([18:60]\), \([60:88]\). For each point of the half-turn family it forms
\[
 E=S H_0 S^T-H_1
\]
and records the maximum Frobenius norm of each block \(E_{ji}=P_jEP_i\), with \(P_i\) the cellular-degree projections.

### Complete nine-block result

The workflow log for run #31, commit `955132e`, prints all nine maxima (full precision):

| Source → target | \(C_0\) | \(C_1\) | \(C_2\) |
|---|---:|---:|---:|
| \(C_0\) | 0.0 | 47.336956450710744 | 0.0 |
| \(C_1\) | 47.336956450710744 | 0.0 | 3.1113051810518737 |
| \(C_2\) | 0.0 | 3.111305181051874 | 0.0 |

Thus the diagonal-degree blocks and the \(C_0\leftrightarrow C_2\) blocks have zero residual at the reported precision; the nonzero support is confined to the four adjacent-degree blocks. The two opposite-direction maxima agree to the displayed precision. This is a statement about **Frobenius maxima**, not proof that the signed matrices satisfy \(E_{10}=E_{01}^T\) or \(E_{21}=E_{12}^T\).

### Aggregate diagnostics from the same run

| Check | Value |
|---|---:|
| Coframe-map orthogonality error | \(3.8678829164750456\times10^{-15}\) |
| Reverse-composition error | 4.313270910744799 |
| Maximum operator-covariance Frobenius residual | 66.9445658140597 |
| Endpoint kernel seam residual | 1.4092514033348649 |
| Induced 4D orthogonality error | 1.4025174578470088 |
| Induced 4D involution error | 1.4035795184141444 |
| BGTD half-turn angle covariance on 21 edges | \(1.3322676295501878\times10^{-15}\) |

The induced 4D eigenvalues printed by the audit are
\[
-0.9993661556579103\pm0.00047082833979328337i,
\quad
-0.08887757489353085\pm0.019287007448115387i.
\]
The current induced matrix is therefore not numerically an involution or an orthogonal matrix.

The run executed both the audit script and its regression test; pytest reported **1 passed**. This green test deliberately certifies the negative diagnosis: the coframe blocks are orthogonal, but the present candidate fails operator intertwining and half-loop conditions. It is not a PASS for a geometric Majorana lift.

## 4. A common formal language, not yet a common defect

For a typed comparison let \(H_0,H_1\) act on the source/target 88-dimensional stalk spaces and let \(S\) map source to target. The concrete residual is
\[
 E=SH_0S^T-H_1.
\]
For the orthogonal degree decomposition, with projections \(P_i\) onto \(C_i\), its blocks are
\[
 E_{ji}=P_j E P_i.
\]
The workflow reports maxima of their Frobenius norms over the sampled family. It does not archive the signed block matrices in the committed output.

The exact Pappus defect \(ab-ba\) lives in a division ring. The GEOM-NARESSI-38 residual lives in real floating-point matrices. A theorem relating them would require a specified representation of the division-ring commutator in the cellular operator spaces, together with a proved intertwiner and normalization.

## 5. Falsifiable bridge tests

The proposed bridge between Pappus and the operatorial defect remains OPEN. It becomes meaningful only after the following data are fixed.

1. Retain the generated JSON and signed residual matrices, not only the printed block norms.
2. Compare \(E_{10}\) with \(E_{01}^T\), and \(E_{21}\) with \(E_{12}^T\), at each sampled parameter value. Equality of maxima is insufficient.
3. Identify geometrically defined operators \(A,B\) whose commutator would represent Pappus noncommutativity; do not choose them by fitting the observed residual.
4. Construct a candidate map \(\rho\) from the division-ring commutator space into the relevant cellular block and test an exact identity such as
   \[
   E_{ji}=L_{ji}\,\rho(ab-ba)\,R_{ji}.
   \]
5. Check equivariance under the B7 half-turn and gauge/frame covariance.
6. Use commuting and quaternionic control cases under the same construction.

A fit of the form \(\|E_{ji}\|\approx c\|ab-ba\|\) is only numerical evidence and is not sufficient.

## 6. Relation to the harmonic/trigram dossier

GEOM-NARESSI-01G/01H supplies the harmonic-quadrangle and trigram torsor actions. Those are combinatorial/projective actions whose compatibility with the gradient/baricentre operator still has to be proved. The present dossier therefore records three distinct layers:

- projective incidence obstruction: \(ab-ba\);
- finite label symmetry: \(V_4\), its affine tetrad action, and the separately defined harmonic stabilizer;
- operatorial transport obstruction: \(E=SH_0S^T-H_1\) and its cellular-degree blocks.

No canonical map identifying these layers is asserted here. In particular, a Singer rotation or a trigram permutation cannot explain the repeated numerical residuals without an explicit intertwiner.

## 7. Next mathematical step

The next experiment is not another norm comparison. It is to preserve the **signed block matrices at every sampled \(\theta\)** and test the transpose relations and their parameter dependence. If those relations hold, investigate whether they follow from self-adjointness plus a degree-reversing symmetry; if they fail, identify the actual blockwise symmetry law. Only after that should one attempt to represent the Pappus commutator in a cellular block.

## 8. Epistemic register

- **PROVED:** the displayed division-ring Pappus coordinate calculation has final residual \(ab-ba\).
- **EXACT_CERTIFICATE:** the quaternion choice \((a,b)=(i,j)\) gives residual \(2k\ne0\).
- **NUMERIC:** the nine block maxima and aggregate diagnostics above, reproduced from the successful Actions log for commit `955132e`; the audit and its regression test both completed successfully.
- **OPEN:** the signed block matrices and transpose identities; any theorem identifying the operatorial residual with the Pappus commutator; any canonical equivariant bridge from harmonic/trigram symmetries to the B7 cellular operators.

---
This dossier preserves the observed defect, gives the complete reproducible numerical block report, and states the evidence still required to decide whether the Pappus and B7 operator defects are manifestations of one structure.


## 9. Fresh-branch regression after the archived numerical run

A later revision of the GEOM-NARESSI-38 source on PR #2030 was tested on head commit `2743605fc679f5bdd5e80cc820d3c968b60085e7` by Actions run [#59](https://github.com/fabianleonaressi95/theorem/actions/runs/53300547506). That run **failed before producing new numerical output**. The audit stopped in `build_coframe_lift` while transporting the vertex-star frame at (B):
`
AssertionError: equivariant path endpoint mismatch at B: ['U5', 'U6', 'U0'], expected L5->L0
`
The regression test was skipped because the audit script exited first.

This is a new source-level failure introduced by the later path-equivariance check; it does not retroactively erase the successful run #31 on commit `955132e`, from which the nine-block table above was recovered. It does mean the numerical table is a reproducible result for that earlier commit, not a result of the current PR #2030 head. The next correction must inspect the vertex-star path/action convention at (B), especially the expected image path (L5\to L0) versus the returned (U5\to U6\to U0), and then rerun the full audit and test. Do not patch by weakening or deleting the assertion without proving the correct equivariant path map.

**Current state:** PR #2042 remains draft/open/unmerged. PR #2030 remains draft/open/unmerged. No merge was performed.
