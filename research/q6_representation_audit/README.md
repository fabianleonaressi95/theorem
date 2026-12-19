# Q6 representation audit (Q6-REP-001)

**Current status (2026-12-19):** the user-run GAP 4.11.1 full 36D tensor-intertwiner replay passed. This is an exact finite computation over GF(2), not a Lean/formal proof and not a claim that the 64-dimensional permutation module is semisimple.

## Scope

Let
\[
G=GL(3,2)_L\times GL(3,2)_R
\]
act independently on
\[
X=\mathbb F_2^3\times\mathbb F_2^3,\qquad |X|=64.
\]
The four orbits have sizes \(1,7,7,49\). For the permutation module
\(R=\mathbb F_2[X]\), the recorded quotient is \(Q=R/Inv\), where
\(Inv\) is the four-dimensional orbit-constant submodule.

The detailed module and composition-factor audit is in
[01_permutation_module_quotient.md](01_permutation_module_quotient.md).

## Current exact computational results

- \(\dim R=64\), \(\dim Inv=4\), and \(\dim Q=60\).
- The explicit inclusion/retraction calculation gives \(p=i^T\) and
  \(ip=I_4\) over GF(2), so
  \[
  R\cong Inv\oplus Q\cong\mathbf1^{\oplus4}\oplus Q.
  \]
  This is an explicit splitting, not an application of Maschke's theorem.
- The five returned quotient summands have dimensions \([6,6,6,6,36]\).
  The four 6D summands form two isomorphism pairs; together they contribute
  eight 3D composition factors (four isomorphism classes, each with
  multiplicity 2). The 36D summand contributes four pairwise non-isomorphic
  9D composition factors. Thus the full 60D quotient has composition-factor
  dimension profile \(3^8+9^4\), not the 36D summand by itself.
- For \(U_L=\texttt{compsQ[2]}\), \(U_R=\texttt{compsQ[1]}\), and
  \(W_{36}=\texttt{compsQ[5]}\), the user-run GAP computation reports
  \[
  \dim\operatorname{Hom}_G(W_{36},U_L\boxtimes U_R)=1,
  \qquad \operatorname{rank}(P)=36.
  \]
  All four generator intertwining equations evaluate to `true`.
  Hence the computed modules are isomorphic.

## Archived matrix

The 36-by-36 matrix over GF(2) is archived at
[`scripts/Q6_REP_001_intertwiner_P.g`](scripts/Q6_REP_001_intertwiner_P.g)
within this audit directory. It defines `Q6_P` in GAP syntax.

- File size: **11,185 bytes**
- SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`
- Git blob SHA-1: `2a4a027eecaee19f7c22850f033016377e291f00`
- Reported GAP version: **4.11.1**
- Webb `reps.g` SHA-256 reported by the successful replay:
  `d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8`

The successful replay was user-executed. The current reorganized repository tree
contains the matrix artifact but not the standalone launcher or GAP audit
source, so this README does not claim an independently rerunnable checkout.

## Epistemic policy

- **PROVED:** mathematical proof independent of a particular run.
- **EXACT COMPUTATIONAL OBSERVATION:** exact finite computation reported from a specified run.
- **EXACT_CERTIFICATE:** finite exact artifact independently replayable/checkable from pinned inputs.
- **NUMERIC:** floating-point or heuristic output.
- **CONDITIONAL:** conclusion depending on stated hypotheses.
- **OPEN:** not established.

The orbit checkpoint and module calculations have been run by the user in GAP and recorded as exact finite-field observations. A pinned GAP/reps source environment and standalone replay are still required before assigning the stronger EXACT_CERTIFICATE label.


## Full 36D tensor-product replay (new checkpoint)

A second replay script now reconstructs the product action, permutation module,
fixed submodule, quotient, its returned indecomposable summands, and the full
36-dimensional tensor-product intertwiner:

- GAP source: `scripts/audits/q6_representation_full_audit.g`
- launcher: `scripts/audits/run_q6_representation_full_audit.sh`
- output matrix: `research/q6_representation_audit/Q6_REP_001_intertwiner_P.g`

Run from the repository root:

```sh
bash scripts/audits/run_q6_representation_full_audit.sh
```

The launcher expects the locally installed Peter Webb source at
`$HOME/gap-local/reps.g`, or at the path specified by `Q6_REPS_GAP`.
It checks the user-reported SHA-256
`d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8`
before starting GAP. The GAP script currently pins GAP 4.11.1 and computes
the Hom space using an explicit right-action equation solver. It asserts
`dim Hom(W36,U_L tensor U_R)=1`, rank 36, and all four generator equations,
then writes the actual intertwiner matrix as executable GAP data.

**Replay status: PASSED in the user's GAP 4.11.1 environment.** The launcher
reported `PASS_FULL_36D_TENSOR_ISOMORPHISM`, Hom dimension 1, Hom basis rank
36, intertwiner rank 36, and all four generator equations true. The generated
matrix was supplied and inspected as a 36×36 GF(2) matrix (11,185 bytes).
SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`. The serialized matrix still needs to be committed to
the repository; until then the audit records its digest but does not claim
the matrix file is already present on the PR branch.


## Serialized intertwiner artifact

The uploaded `Q6_REP_001_intertwiner_P.g` is 11,185 bytes and has 36 rows of 36 entries over GF(2). SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`. The replay passed; the actual serialized file is awaiting repository commit.
The 36D tensor isomorphism is an **EXACT COMPUTATIONAL OBSERVATION**, not yet
an independently replayable **EXACT_CERTIFICATE**. No Lean proof,
independent CI replay, or semisimplicity claim is made.
