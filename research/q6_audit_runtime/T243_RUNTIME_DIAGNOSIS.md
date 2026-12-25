# T243 exact audit: runtime diagnosis and staged remediation

**Status: OPEN — runtime failure diagnosed; mathematical assertions remain unclassified until the audit completes.**

## 1. Reproduced CI evidence

Workflow: `.github/workflows/t243-covariant-weitzenbock.yml`

Run: [51438912584](https://github.com/fabianleonaressi95/theorem/actions/runs/51438912584), PR #1297 merge commit `d32a36c6b5ac1d1fdac12765d6973b26eb606c46`.

Observed sequence:

- T228 base audit completed successfully.
- T243 exact audit started at 21:10:57 UTC.
- The T243 process was still running when the job was cancelled at 22:40:56 UTC.
- The T243 test step was skipped because the audit process did not return.
- The workflow timeout had already been raised from 10 to 90 minutes in commit `8ccd17c73c6f761fd84bc905c9a6fc60b702efdc`.

This is a **runtime/termination failure**, not a failed mathematical assertion. The run supplies no result for the T243 assertions and must not be labelled a mathematical counterexample.

## 2. Likely cost centres in the current implementation

The audit builds exact rational matrices with SymPy. The source contains several repeated expensive operations:

1. `gauss_jordan_solve` is used to reconstruct edge transports and again for the 720 adjacent-edge pairs in the full vertex-star construction.
2. Gram blocks are inverted individually while assembling `G0inv`, `G1inv`, and `G2inv`.
3. Dense 360-by-360 block operators are assembled and compared through repeated 4-by-4 slicing in nested loops.
4. The full audit computes the bundle Hodge operator, rough candidate, holonomy-curvature candidate, and residual diagnostics in one uninterrupted call. A timeout therefore loses all intermediate progress.

These are profiling targets, not yet proven to be the unique bottleneck. No algebraic identity or exact residual is changed by this diagnosis.

## 3. Remediation sequence

### Stage A — preserve cheap exact certificates

Keep the already finite local checks as a fast stage:

- covariance ranks and support intersections;
- 90 edge transports and their isometry/fixed-intersection checks;
- 60 face holonomy reflection checks;
- the 80-by-80 connection stiffness symmetry check.

Each stage should emit a compact JSON checkpoint before proceeding.

### Stage B — remove repeated exact solves

Cache coordinate transports by ordered vertex pair and cache each fibre Gram matrix and its inverse once. For the full-star calculation, derive the transport from the already cached edge transports and compose the small matrices; do not solve the same 4-by-4 coordinate equation repeatedly.

### Stage C — assemble by sparse block support

Construct the set of nonzero 4-by-4 block positions from the combinatorial incidence data (vertex stars, face-edge incidences, and edge-face adjacency). Iterate only over those positions. Avoid scanning every possible block pair and extracting SymPy submatrices merely to test whether a block is zero.

Keep the exact rational 4-by-4 block values and the existing equality assertions.

### Stage D — independent verifier

Separate certificate production from verification. The verifier should read the emitted sparse block data and check:

- dimensions and index sets;
- exact block symmetry/self-adjointness;
- exact Hodge splitting;
- exact residual block count and selected nonzero witness blocks;
- the final candidate status.

The verifier must not repeat the expensive transport search or matrix construction.

## 4. Resource policy

Do not increase the timeout again as the primary fix. Use bounded stages with explicit elapsed-time and peak-memory reporting. A stage that exceeds its budget should stop with status `INCOMPLETE_RESOURCE_BUDGET`, preserving earlier checkpoints. It must not emit `EXACT_CERTIFICATE`.

The user's local machine has 4 GiB RAM, so local replay must default to small bounded stages. Full global construction belongs in CI or a machine with an explicitly declared memory budget.

## 5. Separate S6/Artinian audit

The S6 degree-three rank script is a different computation and must be optimized independently. Its input dimensions are 73,946 degree-three rows and 68,782 relation columns (7 times 9,826 degree-two monomials). Its current sparse modular elimination stores pivot columns as Python dictionaries and may suffer fill-in.

Do not infer a mathematical failure from its runtime. First record stage timings, maximum pivot support, reduction count, and peak memory. Then benchmark alternative pivot ordering or sparse representations on small deterministic subinstances before changing the full computation.

## 6. Epistemic status

- **PROVED:** none of the global T243 Weitzenböck candidate identities is promoted by this runtime diagnosis.
- **EXACT_CERTIFICATE:** the T228 base audit passed in the cited CI run; the timeout chronology is directly recorded in the workflow logs.
- **OPEN:** T243 full exact audit and its test suite; optimized replay and independent verifier.
- **OPEN:** S6/Artinian optimized rank replay unless a completed certificate is separately recorded.

The next code change should implement Stage A checkpoints and cached transport/Gram data first, then run a bounded profile. Only after measured timings should the sparse block assembly be refactored.
