# T294 — Exact stabilizers of the DH degree-five kernels

**Status:** CI passed on the original audit. This report corrects the interpretation and output labels; rerun CI on this correction before treating the revised report as verified.

## Exact result

For both degree-five blocks, the rational kernels have dimensions 2 and 3, respectively. The exact stabilizer in the tested 120-element signed action has order 2:
\[
\operatorname{Stab}(K_+)=\operatorname{Stab}(K_-)
=\{(e,0),(e,1)\}.
\]
Here \(e=(0,1,2,3,4)\) is the identity permutation in the **five-coordinate ambient representation**, and the second component is the complement/sign bit. The JSON key has been corrected accordingly; this five-coordinate tuple is not a permutation of the six Sylow-5 subgroups.

The nonidentity element is therefore the central sign factor, not a nontrivial permutation in the A5 action. In the plus sector it acts as \(+I\); in the minus sector it acts as \(-I\). Both preserve every linear subspace, so this order-two stabilizer is forced by the scalar sign action.

Consequently, the sharper statement is:
- the stabilizer inside the permutation/A5 component is **trivial** in both sectors;
- the full signed stabilizer is exactly the central \(C_2\);
- this does **not** exhibit a new Möbius symmetry or a Cartan symmetry.

## Exact audit

For each sign sector the code recomputes the rational kernel \(K=\ker B\) and tests
\[
B\rho(g)K=0
\]
for all 120 elements. It verifies the preserving set, identity, inverse closure, multiplication closure, and the involution relation. The residual-rank histogram is \(\{0:2,2:118\}\).

The original CI run passed all eight steps, including the exact audit, unit tests, JSON validation and artifact upload. The corrected output-key/report revision requires a fresh CI run.

## Reproduction

\`\`\`bash
python -m audits.t294_dh5_kernel_stabilizer
python -m unittest tests.test_t294_dh5_kernel_stabilizer -v
\`\`\`

## Epistemic ledger

| Claim | Status |
|---|---|
| Rational kernel dimensions (2 and 3) | EXACT_CERTIFICATE |
| Full signed stabilizer is central \(C_2\) | EXACT_CERTIFICATE |
| Stabilizer in permutation component is trivial | EXACT_CERTIFICATE |
| New Möbius geometric symmetry | OPEN (not established) |
| Identification with \(D_5^{IV}\) Cartan modes | OPEN |
