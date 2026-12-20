# T294 — Exact stabilizers of the DH degree-five kernels

**Status:** exact audit submitted for CI; draft PR, no merge.

## Question

T293 showed that each T291 kernel is preserved by exactly two elements of the signed \(A_5\times C_2\) action. This task identifies those elements and verifies their subgroup structure.

## Exact method

For each sign sector, the audit recomputes the rational kernel \(K=\ker B\), then tests \(BK^{-1}\) in the explicit form
\[
B\rho(g)K=0
\]
for every one of the 120 group elements. It records all preserving elements and verifies identity, inverse closure, and multiplication closure. It also checks that the unique nonidentity element squares to the identity.

## Scope

If the audit passes, each kernel has an exact order-two stabilizer. This does **not** make either kernel an invariant subrepresentation of the full \(A_5\times C_2\), nor does it identify a Cartan mode or a \(D_5^{IV}\) eigenfunction.

## Reproduction

```bash
python -m audits.t294_dh5_kernel_stabilizer
python -m unittest tests.test_t294_dh5_kernel_stabilizer -v
```

## Epistemic ledger

| Claim | Status |
|---|---|
| Preserving elements | EXACT_CERTIFICATE if CI passes |
| Stabilizer is cyclic of order two | EXACT_CERTIFICATE if CI passes |
| Geometric interpretation | OPEN |
| D5-IV identification | OPEN |


## Correction after first CI attempt

The first run exposed a coordinate-model mismatch in the identity check: the ambient group is stored as a permutation of five coordinates together with a complement bit, whereas the six-point permutation occurs only in the induced Sylow-5 action. The identity is therefore \(((0,1,2,3,4),0)\), not a six-coordinate identity. The audit now uses the correct ambient identity and reruns the exact subgroup checks.
