# Q6 representation audit (Q6-REP-001)

**Status: OPEN / computational audit with a recorded user-run GAP session.** The orbit, fixed-space, quotient, Hom-space, and rank observations are documented in [01_permutation_module_quotient.md](01_permutation_module_quotient.md). This is not yet a pinned standalone replay or an irreducible decomposition.

## Purpose

Audit the action of finite groups on the 64 vertices of
\[
Q_6 = \mathbb F_2^3 \times \mathbb F_2^3.
\]
The first checkpoint is the independent product action of
\(GL(3,2)\times GL(3,2)\). It should have four orbits, with sizes
\(1,7,7,49\), classified by whether each coordinate is zero.

This is an orbit statement, **not** a claim that the 64-dimensional
permutation module is a direct sum of irreducible modules.

## Why GAP Reps

Peter Webb's `reps` source defines concrete operations for finite-group
representations, including `Rep`, `PermGroupToRep`, `FixedPoints`,
`TensorProductRep`, `DualRep`, `SubmoduleRep`, `QuotientRep`,
`HomBasis`, `DimHom`, and `Decompose`. The source documents that
`SubmoduleRep` and `QuotientRep` expect invariant subspaces; the caller
must verify invariance. The `Decompose` documentation describes outputs as
"probably indecomposable", so computational output is not itself a proof.

Source: https://www-users.cse.umn.edu/~webb/GAPfiles/reps

## Reproducibility

Run the first checkpoint with GAP:

```sh
gap -q scripts/audits/q6_representation_audit.g
```

The script uses standard GAP functionality and does not silently assume that
the external `reps` file has been installed. A later checkpoint will load a
pinned copy of that source and record its checksum and GAP version.

## Planned checkpoints

1. **Orbit audit (this PR):** verify the four product-action orbits and the
   cardinality 64.
2. **Permutation module (session recorded):** the 64-point permutation module over GF(2) has a 4-dimensional fixed submodule and a 60-dimensional quotient with no fixed vectors. See [01_permutation_module_quotient.md](01_permutation_module_quotient.md).
3. **Equivariant maps:** use `HomBasis` and `DimHom` to test intertwiner
   spaces between independently constructed modules.
4. **Subquotients and decomposition (initial session recorded):** the quotient's `Decompose` output has dimensions [6,6,6,6,36]; Hom spaces and full-rank intertwiners identify two pairs of isomorphic 6-dimensional components. Simplicity and splitting of the original short exact sequence remain OPEN.
5. **Comparison groups:** distinguish the actions of (GL(3,2)), the
   Hamming-cube group (B_3), and their actual common subgroup; do not
   conflate groups of different orders or actions.
6. **Geometry/sheaf bridge:** only after the finite-group audit, test whether
   continuous binocular/vesica data admit an equivariant sampling map.

## Epistemic policy

- **PROVED:** mathematical proof independent of a particular run.
- **EXACT_CERTIFICATE:** finite exact computation with reproducible input and
  output, with the certificate independently checkable.
- **NUMERIC:** floating-point or heuristic output.
- **CONDITIONAL:** conclusion depends on stated hypotheses.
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
