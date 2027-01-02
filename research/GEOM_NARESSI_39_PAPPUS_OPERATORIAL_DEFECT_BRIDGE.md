# GEOM-NARESSI-39 — Pappus defect and operatorial closure residual

**Status:** mixed: PROVED / NUMERIC-REPORTED / OPEN  
**Scope:** connect the exact noncommutative Pappus obstruction to the independently reported block residual in the gradient/baricentre covariance audit, without identifying them prematurely.

## 1. Purpose and epistemic boundary

This dossier records two defects that may be structurally related but are not yet proved to be the same invariant.

1. The **Pappus commutator defect** is an exact algebraic quantity in a projective plane coordinatized by a division ring:
   [
   \Delta_P(a,b)=ab-ba.
   ]
2. The **operatorial covariance defect** is a residual of an attempted intertwining relation:
   [
   \mathcal R=\mathcal T G-G'\mathcal T,
   ]
   where the precise operators, domains, inner products, and block projections must be fixed by the source audit.

Equality of numerical residual norms, or a repeated value in two blocks, does not establish an algebraic identity with \(\Delta_P\).

## 2. Exact Pappus calculation over a division ring

Use the right-column point / left-row line convention. Choose
[
 A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad B_3=(1,1,1).
]
The three initial lines are
[
 A_1B_3=[0,1,-1],\quad A_2B_3=[1,0,-1],\quad
 A_3B_3=[1,-1,0].
]
For parameters \(a,b\) in a division ring, choose
[
 C_2=(a,1,1)\in A_1B_3,\qquad C_1=(1,b,1)\in A_2B_3,
]
with all incidences nondegenerate. Direct intersections give
[
 B_1=(ab,b,1),\qquad B_2=(a,ba,1),
]
and then
[
 C_3=A_1B_2\cap A_2B_1=(ab,ba,1).
]
Since \(A_3B_3\) has equation \(x-y=0\), the final Pappus incidence is equivalent to
[
 ab-ba=0.
]
No factors are commuted in the intermediate calculations. Thus this configuration closes exactly when the selected parameters commute. In the convention \(a\star b=ba\) used in GEOM-NARESSI-01E, the residual is
\(ab-ba=b\star a-a\star b\).

For the quaternion witness \(a=i,b=j\), one has \(ij=k\), \(ji=-k\), and
\[
 \Delta_P(i,j)=2k\ne0.
]
This is an exact counterexample to universal Pappus closure over noncommutative division rings. It does not say that every Pappus configuration in every noncommutative plane fails: the chosen parameters may commute, and degenerate configurations are excluded.

**Epistemic status:** PROVED for the displayed coordinate construction; EXACT_CERTIFICATE for the quaternion witness.

## 3. Operatorial covariance defect: source data to be frozen

The companion audit was reported in a separate working thread under the gradient/baricentre and GEOM-NARESSI-38 line of work. The currently recoverable numerical record is:

| Check | Reported residual |
|---|---:|
| Coframe-map orthogonality | \(3.87\times10^{-15}\) |
| Composition with inverse | \(4.3133\) |
| Operator covariance | \(66.9446\) |
| Kernel closure | \(1.4093\) |
| BGTD angular covariance on 21 edges | \(4.44\times10^{-16}\) |

A later block decomposition was reported as:

| Block | Maximum residual |
|---|---:|
| Block 1 | \(0\) |
| Block 2 | \(47.33696\) |
| Block 3 | \(47.33696\) |

These are **reported numerical values**, not independently reproduced certificates in this dossier. The matrix entries, exact normalization, norm convention, block projectors, source commit, and raw machine-readable output are not yet attached here. Consequently the values must not be used as if they were exact invariants.

The safe conclusion from the available record is limited: the candidate coframe map appears numerically orthogonal, while the reported operator-intertwining and kernel-closure checks are not small; the BGTD angular covariance check is numerically small on the stated 21-edge sample.

## 4. A common formal language, not yet a common defect

Let \(G:V\to W\) and \(G':V'\to W'\) be the operators to be compared, and let \(T_0:V\to V'\), \(T_1:W\to W'\) be the proposed maps. The correct chain-map/intertwining residual is
[
 R_0=T_1G-G'T_0.
]
If the same map is used on both spaces, this reduces to the shorthand \(TG-G'T\), but that shorthand must not conceal different source and target spaces.

For orthogonal block decompositions \(V=\bigoplus_i V_i\), \(W'=\bigoplus_j W'_j\), define projections \(P_i,Q_j\). The block residuals are
[
 R_{ji}=Q_jR_0P_i.
]
The audit must report both the signed matrices \(R_{ji}\) and their norms, with the norm and normalization explicitly specified. Equal block norms do not imply equal block operators, opposite signs, or a shared algebraic cause.

## 5. Falsifiable bridge tests

The proposed bridge between Pappus and the operatorial defect is a research question. It becomes meaningful only after the following data are fixed.

1. **Freeze the source:** identify the exact GEOM-NARESSI-38 commit, script, input matrices, and output artifact that generated the values above.
2. **Reproduce the decomposition:** recompute \(R_0\), every \(R_{ji}\), and the reported norms from exact or high-precision inputs.
3. **Separate symmetric and antisymmetric parts:** for any square parameter/operator block \(M\), compute
   \[
   M_+=(M+M^T)/2,\qquad M_-=(M-M^T)/2.
   \]
   For non-square blocks, use the appropriate adjoint and compare source/target representations rather than applying this formula blindly.
4. **Identify a candidate commutator:** specify two geometrically defined operators \(A,B\), and test whether a residual block is exactly a transported form of \([A,B]=AB-BA\), not merely numerically correlated with its norm.
5. **Check covariance:** verify that the candidate commutator transforms equivariantly under the stated group action and is invariant under allowed changes of frame/gauge.
6. **Use a control case:** repeat with commuting parameters/operators and with the quaternionic \((i,j)\) witness. A proposed identity must distinguish zero commutator from nonzero commutator under the same normalization.

A successful outcome would be an explicit identity such as
[
 R_{ji}=S_{ji}\,\rho(ab-ba)\,T_{ji}
]
with all maps and spaces defined and with a proof of both directions where claimed. A fit of the form \(\|R_{ji}\|\approx c\|ab-ba\|\) is only numerical evidence and is not sufficient.

## 6. Relation to the harmonic/trigram dossier

GEOM-NARESSI-01G/01H supplies the harmonic-quadrangle and trigram torsor actions. Those are combinatorial/projective actions whose compatibility with the gradient/baricentre operator still has to be proved. The present dossier therefore records three distinct layers:

- projective incidence obstruction: \(ab-ba\);
- finite label symmetry: \(V_4\), its affine tetrad action, and the separately defined harmonic stabilizer;
- operatorial transport obstruction: \(R_0\) and its projected blocks.

No canonical map identifying these layers is asserted here. In particular, the Singer rotation or a trigram permutation cannot be used to explain the two equal numerical residuals without an explicit intertwiner.

## 7. Required inputs to close the open part

Attach or identify:
- the exact source commit and file paths for the GEOM-NARESSI-38 gradient/baricentre calculation;
- the full matrices defining the coframe map and the two operators;
- the exact block decomposition and norm convention;
- the raw report that produced \(47.33696\) twice.

Once those are available, add an executable exact/rational audit where possible, floating-point tolerance tests only for genuinely numerical stages, and a regression test for the commuting/quaternionic control cases.

## 8. Epistemic register

- **PROVED:** the displayed division-ring Pappus coordinate calculation has final residual \(ab-ba\).
- **EXACT_CERTIFICATE:** the quaternion choice \((a,b)=(i,j)\) gives residual \(2k\ne0\).
- **NUMERIC-REPORTED:** the orthogonality, covariance, kernel, angular, and block residual values listed in §3, pending source-level reproduction.
- **OPEN:** any theorem identifying the operatorial residual with the Pappus commutator; any explanation of the repeated \(47.33696\); any canonical equivariant bridge from harmonic/trigram symmetries to the gradient/baricentre operators.

---
This dossier is deliberately conservative: it preserves the observed defect, makes the algebraic Pappus obstruction explicit, and defines the exact evidence needed to prove or refute that they are manifestations of one structure.
