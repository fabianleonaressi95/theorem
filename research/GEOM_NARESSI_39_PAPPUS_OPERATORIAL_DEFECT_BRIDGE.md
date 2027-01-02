# GEOM-NARESSI-39 — Pappus defect and operatorial closure residual

**Status:** mixed: PROVED / NUMERIC-REPORTED / OPEN  
**Scope:** connect the exact noncommutative Pappus obstruction to the independently reported block residual in the gradient/baricentre covariance audit, without identifying them prematurely.

## 1. Purpose and epistemic boundary

This dossier records two defects that may be structurally related but are not yet proved to be the same invariant.

1. The **Pappus commutator defect** is an exact algebraic quantity in a projective plane coordinatized by a division ring:
   \[
   \Delta_P(a,b)=ab-ba.
   \]
2. The **operatorial covariance defect** is a residual of an attempted intertwining relation. In the recovered GEOM-NARESSI-38 implementation, it is concretely
   \[
   E(\theta)=S(\theta)H(\theta)S(\theta)^T-H(\theta+\pi),
   \]
   where \(H\) is the symmetrized 88-dimensional B7 Cartan/sheaf operator and \(S\) is the coframe lift constructed from the embedded stalk frames and ambient half-turn.

Equality of numerical residual norms, or a repeated value in two blocks, does not establish an algebraic identity with \(\Delta_P\).

## 2. Exact Pappus calculation over a division ring

Use the right-column point / left-row line convention. Choose
\[
 A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad B_3=(1,1,1).
\]
The three initial lines are
\[
 A_1B_3=[0,1,-1],\quad A_2B_3=[1,0,-1],\quad
 A_3B_3=[1,-1,0].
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
No factors are commuted in the intermediate calculations. Thus this configuration closes exactly when the selected parameters commute. In the convention \(a\star b=ba\) used in GEOM-NARESSI-01E, the residual is
\(ab-ba=b\star a-a\star b\).

For the quaternion witness \(a=i,b=j\), one has \(ij=k\), \(ji=-k\), and
\[
 \Delta_P(i,j)=2k\ne0.
\]
This is an exact counterexample to universal Pappus closure over noncommutative division rings. It does not say that every Pappus configuration in every noncommutative plane fails: the chosen parameters may commute, and degenerate configurations are excluded.

**Epistemic status:** PROVED for the displayed coordinate construction; EXACT_CERTIFICATE for the quaternion witness.

## 3. Recovered GEOM-NARESSI-38 source and operator residual

The source has now been identified in repository `fabianleonaressi95/theorem`, branch `geom-naressi-24-unified-bridge`, within PR #2030 (draft/open/unmerged at the last retrieved state). The exact block diagnostic was added by commit:

- `955132eb3bb3f5d0fba983803b713b39ec76e0a6` — “Resolve GEOM-NARESSI-38 operator covariance by cellular degree”.

Source files at that commit:

- [audit script](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/scripts/audits/geom_naressi_38_b7_cartan_coframe_lift.py)
- [regression test](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/tests/test_geom_naressi_38_b7_cartan_coframe_lift.py)
- [dossier](https://github.com/fabianleonaressi95/theorem/blob/955132eb3bb3f5d0fba983803b713b39ec76e0a6/research/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.md)

The code constructs \(H=\tfrac12(H_{raw}+H_{raw}^T)\), of dimension 88, with stalk decomposition
\[
 C_0\oplus C_1\oplus C_2,\qquad
 \dim(C_0,C_1,C_2)=(18,42,28).
\]
The diagnostic uses slices \([0:18]\), \([18:60]\), \([60:88]\). For each point of the half-turn family it forms
\[
 E=S H_0 S^T-H_1
\]
and reports the Frobenius norm of each block \(E_{ij}\), taking the maximum over the sampled family. In code:
`residual = S@H0@S.T-H1`; `block_cov[f"{a}{b}"] = norm(residual[slice_a,slice_b], "fro")`.

The complete nine-entry table is **not** recoverable from the saved conversation output. The following entries are confirmed from the reported diagnostic:

| Block | Maximum Frobenius residual |
|---|---:|
| \(C_0\to C_0\) | \(0\) |
| \(C_0\to C_1\) | \(47.33696\) |
| \(C_0\to C_2\) | not recovered |
| \(C_1\to C_0\) | \(47.33696\) |
| \(C_1\to C_1\) | not recovered |
| \(C_1\to C_2\) | \(3.11131\) |
| \(C_2\to C_0\) | not recovered |
| \(C_2\to C_1\) | \(3.11131\) |
| \(C_2\to C_2\) | not recovered |

The unreported four values are intentionally left blank rather than inferred. The generated JSON path in the script is `audits/GEOM_NARESSI_38_B7_CARTAN_COFRAME_LIFT.json`; it was not present as a committed file at the retrieved commit, so no raw JSON/stdout certificate is currently attached to this dossier.

The accompanying source dossier records these aggregate numerical checks:

| Check | Reported value |
|---|---:|
| Coframe-map orthogonality | \(3.83\times10^{-15}\) (another rounded report gives \(3.87\times10^{-15}\)) |
| Reverse-composition error | \(4.3132709107\) |
| Operator covariance Frobenius error | \(66.9445658141\) |
| Endpoint kernel seam residual | \(1.4092514033\) |
| Induced 4D involution error | \(1.4035795184\) |
| BGTD half-turn angle covariance on 21 edges | \(4.440892098500626\times10^{-16}\) |

The regression test deliberately **passes by asserting that the current lift is orthogonal but is not an operator intertwiner**. A green test therefore certifies the negative diagnosis, not a successful geometric/Majorana lift.

**Important correction to the earlier summary:** the block values are not three scalar “blocks” of sizes 0, 47.33696, 47.33696. They are entries of a nine-block matrix of Frobenius maxima, indexed by source and target cellular degrees. The equal off-diagonal values are two distinct transposed degree blocks; equality of their norms does not imply equality of the block matrices.

## 4. A common formal language, not yet a common defect

For a typed comparison let \(H_0,H_1\) act on the source/target 88-dimensional stalk spaces and let \(S\) map source to target. The concrete residual is
\[
 E=SH_0S^T-H_1.
\]
For the orthogonal degree decomposition, with projections \(P_i\) onto \(C_i\), its blocks are
\[
 E_{ji}=P_j E P_i.
\]
The code records the Frobenius norms of these blocks. The full signed matrices are not contained in the committed diagnostic output.

The exact Pappus defect \(ab-ba\) lives in a division ring. The GEOM-NARESSI-38 residual lives in real floating-point matrices and is currently a norm diagnostic. A theorem relating them would require a specified representation of the division-ring commutator in the cellular operator spaces, together with a proved intertwiner and normalization.

## 5. Falsifiable bridge tests

The proposed bridge between Pappus and the operatorial defect remains a research question. It becomes meaningful only after the following data are fixed.

1. Re-run the exact GEOM-NARESSI-38 script and retain the generated JSON/stdout, including all nine block maxima and the signed residual matrices.
2. Recover the four missing block maxima and compare \(E_{ij}\) with \(E_{ji}^T\), not only their norms.
3. Identify the geometrically defined operators \(A,B\) whose commutator would represent Pappus noncommutativity; do not choose them by fitting the observed residual.
4. Construct a candidate map \(\rho\) from the division-ring commutator space into the relevant cellular block and test an exact identity of the form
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

No canonical map identifying these layers is asserted here. In particular, the Singer rotation or a trigram permutation cannot be used to explain the two equal numerical residuals without an explicit intertwiner.

## 7. Remaining source-level work

The exact script and test are now identified, but a full reproducibility package still requires:
- a successful fresh run of the script on its full dependency set;
- committed JSON/stdout output;
- all nine block maxima and preferably signed block matrices;
- exact or higher-precision input data if an exact arithmetic claim is intended.

Once these are available, add an executable regression test for the full nine-block report and commuting/quaternionic control cases.

## 8. Epistemic register

- **PROVED:** the displayed division-ring Pappus coordinate calculation has final residual \(ab-ba\).
- **EXACT_CERTIFICATE:** the quaternion choice \((a,b)=(i,j)\) gives residual \(2k\ne0\).
- **NUMERIC-REPORTED:** the GEOM-NARESSI-38 coframe, covariance, kernel, angular, and five recovered block residual values; the diagnostic convention is now source-verified, but the complete output has not been rerun and archived here.
- **OPEN:** the four missing block maxima and signed block matrices; any theorem identifying the operatorial residual with the Pappus commutator; any explanation of the repeated \(47.33696\); any canonical equivariant bridge from harmonic/trigram symmetries to the B7 cellular operators.

---
This dossier is deliberately conservative: it preserves the observed defect, identifies the exact source computation, and specifies the evidence needed to prove or refute whether the two defects are manifestations of one structure.
