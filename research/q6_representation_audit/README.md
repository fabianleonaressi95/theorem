# Q6 representation audit (Q6-REP-001)

**Repository status (2026-12-19):** the serialized 36×36 intertwiner is present in `main`. Its canonical path is
`research/q6_representation_audit/scripts/Q6_REP_001_intertwiner_P.g`.
The matrix is over GF(2). This audit distinguishes the exact arithmetic certificate for the supplied generator matrices from the GAP observations about the construction and uniqueness of the Hom space.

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

## Recorded GAP results

The user-run GAP 4.11.1 computation records:

- \(\dim R=64\), \(\dim Inv=4\), and \(\dim Q=60\).
- The explicit inclusion/retraction calculation gives \(p=i^T\) and
  \(ip=I_4\) over GF(2), hence
  \[
  R\cong Inv\oplus Q\cong\mathbf1^{\oplus4}\oplus Q.
  \]
  This is an explicit splitting, not an application of Maschke's theorem.
- The five returned quotient summands have dimensions \([6,6,6,6,36]\).
  The full 60D quotient has recorded composition-factor dimension profile
  \(3^8+9^4\); this profile must not be attributed to the 36D summand alone.
- For \(U_L=\texttt{compsQ[2]}\), \(U_R=\texttt{compsQ[1]}\), and
  \(W_{36}=\texttt{compsQ[5]}\), the GAP run reports
  \[
  \dim\operatorname{Hom}_G(W_{36},U_L\boxtimes U_R)=1,
  \qquad \operatorname{rank}(P)=36.
  \]
  The four generator intertwining equations were reported true.

The Hom-dimension-one result and the construction of the representations remain
**EXACT COMPUTATIONAL OBSERVATIONS** from the user-run GAP session. The Python
checker below does not recompute the Hom space or independently reconstruct
the representations from the original permutation action.

## Archived intertwiner

The matrix is already committed at:

`scripts/Q6_REP_001_intertwiner_P.g`

(relative to this directory). It defines `Q6_P` in GAP syntax.

- Shape: **36 × 36**
- Field: **GF(2)**
- File size: **11,185 bytes**
- SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`
- Git blob SHA-1: `2a4a027eecaee19f7c22850f033016377e291f00`
- GAP version reported for the originating run: **4.11.1**
- Peter Webb `reps.g` SHA-256 reported for that run:
  `d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8`

## Independent arithmetic checker

The checker is in `independent_checker/q6_verify_p.py`; its pinned generator
input is `independent_checker/data/Q6_REP_001_generators.json`.

Run from the repository root:

```sh
python -m unittest discover -s research/q6_representation_audit/independent_checker/tests -v
```

The integration test loads the committed matrix and generator JSON, then checks:

1. the matrix parses as exactly 1,296 GF(2) entries;
2. its rank is 36;
3. the SHA-256 matches the archived matrix digest above;
4. all four row-action equations hold:
   \[
   \rho_W(g_i)P=P\rho_U(g_i),\qquad i=1,2,3,4.
   \]

The generator JSON records that its matrices were transcribed from the archived
GAP record. Therefore this is an independent replay of the finite-field
arithmetic **conditional on those pinned generator matrices**, not an
independent derivation of the representations or a full reconstruction of
the GAP decomposition. A GitHub Actions workflow runs these tests on pushes
and pull requests.

## Epistemic status

- **PROVED:** mathematical proof independent of a particular run.
- **EXACT COMPUTATIONAL OBSERVATION:** exact finite computation reported from a specified run.
- **EXACT_CERTIFICATE (relative):** a finite artifact whose stated arithmetic claims are independently checkable from pinned inputs.
- **NUMERIC:** floating-point or heuristic output.
- **CONDITIONAL:** conclusion depending on stated hypotheses.
- **OPEN:** not established.

The intertwiner's invertibility and four intertwining identities are suitable
for **EXACT_CERTIFICATE relative to the archived generator matrices** once the
repository test run passes. The GAP Hom-space dimension, the provenance of the
generator matrices from the original module construction, and a Lean proof
remain separate claims; they are not certified by the Python checker.

No semisimplicity claim for the 64-dimensional permutation module is made.
