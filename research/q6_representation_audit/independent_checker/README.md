# Independent checker for Q6-REP-001 matrix P

This directory contains a small Python verifier that does **not** call GAP,
Webb's `reps.g`, MeatAxe, or the original Hom-space construction.

## What it checks

1. Parses the archived `Q6_P` assignment from GAP syntax as a 36 x 36
   matrix over GF(2).
2. Computes its rank using standalone Gaussian elimination over GF(2).
3. Reads independently supplied generator matrices for the source module
   `W36` and target module `U_L tensor U_R`.
4. Checks, generator by generator, the exact identity
   `P * rho_W(g) = rho_U(g) * P` over GF(2).
5. Emits a JSON report with hashes of both inputs and per-generator results.

The checker verifies a supplied certificate. It does not construct either
representation and does not establish that the supplied generator matrices
are the correct representations of the intended group action. That requires
a separate, independently documented input-generation step.

## Input format

The generator JSON must have this shape:

```json
{
  "generator_names": ["g1", "g2"],
  "rho_W": [[[0, 1], [1, 0]], [[1, 0], [0, 1]]],
  "rho_U": [[[0, 1], [1, 0]], [[1, 0], [0, 1]]]
}
```

The example is schematic only: in the actual Q6-REP-001 run, every matrix
must be 36 x 36 and entries must be integer 0 or 1. The source and target
arrays must use the same named generators in the same order.

## Run

```sh
python3 scripts/q6_verify_p.py \
  --matrix scripts/Q6_REP_001_intertwiner_P.g \
  --generators path/to/independent_generators.json \
  --output q6_rep_001_verification.json
```

Run unit tests from this directory:

```sh
python3 -m unittest discover -s tests -v
```

## Current status

**INCOMPLETE as an end-to-end certificate.** The checker implementation is
independent of GAP and Webb's representation routines. The archived matrix
has been parsed independently: 1,296 GF(2) entries and rank 36. Unit tests
cover parsing/matrix arithmetic and a synthetic identity-intertwiner case.

The repository does not yet archive the four 36 x 36 source/target generator
matrix pairs used in the original GAP check, reconstructed independently.
Until those pinned inputs are supplied and the actual four equations pass,
this project must not report an independent PASS for the Q6 tensor
isomorphism.
