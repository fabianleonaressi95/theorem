# T245 — GitHub Actions archive-backed matrix replay

**Purpose.** This is the executable GitHub Actions entry point for applying the T245 transporter calculation to the two original, hash-pinned archives. The calculation itself is implemented in `scripts/audit_t245_fibonacci_q6_triplets.py`; the underlying Q6 action lifts are imported from `scripts/audits/rgs_q6_oh16_stabilizer_classification.py`.

## Immutable inputs

| Input | Required SHA-256 |
|---|---|
| `188D_FINAL_BUNDLE.zip` | `a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2` |
| `A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip` | `7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922` |

The workflow refuses different bytes. The two URLs are supplied only at manual dispatch; they are not committed to the repository. Use HTTPS URLs that allow unauthenticated download by a GitHub-hosted runner. Do not place credentials or signed secrets in a public workflow input.

## What the archive replay computes

1. Reconstructs the 48 signed coordinate permutations preserving the archived 64-point configuration and selects the 16 preserving Q6 adjacency.
2. Builds all 16 induced nodal lifts and all 16 signed edge-cochain lifts.
3. Checks the chain-map identity (B D_g=T_g B) for every group element.
4. Converts the stored binary64 entries to common-denominator dyadic integers and tests, by exact rational row-space equality, all four directed transporter problems:
   - nodal (A	o B);
   - nodal (B	o A);
   - corrected-edge (A	o B);
   - corrected-edge (B	o A).
5. Emits every successful group-element index and its exact (3\times3) coefficient map (R_g).
6. Computes the archive's (K_0)-restricted Gram tensors (J_A^T K_0J_A), (J_B^T K_0J_B), the cross block (J_A^T K_0J_B), their anisotropic traceless parts, eigenvalues, and scalar invariants.

The transporter test is distinct from the stabilizer test. Trivial stabilizers do not imply that no group element transports one triplet to the other.

## Run it in GitHub

Open **Actions → T245 exact archive matrix replay → Run workflow** and provide both HTTPS download URLs. The workflow verifies the hashes before reading either archive. It then uploads `T245_ARCHIVE_MATRIX_REPLAY.json` as the artifact `t245-archive-matrix-replay`.

If no URLs are supplied, only the self-contained combinatorial certificate and unit tests run. This does **not** count as an archive replay.

## Current epistemic status

- Fibonacci/composition/hexagram/reversal/tensor identities: `EXACT_CERTIFICATE`.
- Archived group order and stabilizer facts: covered by the separate archive certificate already in the repository.
- New directed transporter sets and the actual replay JSON: `OPEN / NOT RUN` until the manual workflow completes successfully with both hash checks passing.

No transporter, Anti-Twin realization, or physical symmetry is asserted in advance.
