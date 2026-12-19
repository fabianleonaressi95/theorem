# Q6 cap support versus coherence: preparation-selection audit

**Scope:** finite-dimensional numerical audit of the Q6 magnetic-adjacency toy model. It tests whether support on the two antipodal caps is sufficient to determine a positive linear response. It does not identify a physical PSU state or derive QAT microphysics.

## 1. Two inequivalent meanings of “uniform on the caps”

Let C = W+ union W-, with |C| = 14, and let K_t be the response operator defined in Q6_QAT_RESPONSE_OPERATOR.md.

The maximum-entropy density matrix subject only to support in C is
    rho_ME = (1/14) sum_{v in C} |v><v|.
The coherent equal-amplitude pure state is instead
    |u_C> = (1/sqrt(14)) sum_{v in C} |v>,
    rho_coh = |u_C><u_C|.

They have the same support and diagonal probabilities, but different off-diagonal coherence.

At t = 0.5, the numerical audit gives:
- Tr(rho_ME K_t) = 0;
- <u_C|K_t|u_C> = +0.0385938036345.

In this model the diagonal entries of K_t on the cap support vanish, explaining the first result. The positive value of the coherent state comes from off-diagonal terms; it is not a consequence of cap support alone.

## 2. Antipodal parity blocks

The antipode S(v) = v XOR 63 commutes with K_t. The space splits into 32-dimensional even and odd parity blocks. At t = 0.5 and tolerance 1e-8, each block has 7 positive, 7 negative, and 18 near-zero eigenvalues.

Thus neither antipodal parity sector is positive semidefinite. Antipodal symmetry does not supply the missing sign-selection principle.

## 3. Coherence interpolation

For 0 <= gamma <= 1, define the valid density matrix
    rho_gamma = (1-gamma) rho_ME + gamma rho_coh.
This preserves cap support and antipodal invariance while varying coherence. Since the mixed-state response is zero, the response varies linearly from zero to the coherent-state value. This is a controlled diagnostic, not a physical decoherence law.

## 4. Epistemic status

- **EXACT (definition):** the two density matrices have identical cap support and diagonal probabilities but differ in off-diagonal coherence.
- **NUMERIC:** the response values and parity-block eigenvalue counts for the specified toy Hamiltonian at t = 0.5.
- **CONCLUSION WITHIN THE TOY MODEL:** cap support and antipodal symmetry alone do not select a positive response; coherence changes the response.
- **OPEN:** a PSU-derived mechanism that prepares or protects the required coherence; the map from the two PSU sheets to Q6 states; QAT microphysics.

A physical proposal must derive the coherence parameter or density matrix independently of the desired polarization sign. Choosing gamma > 0 because it gives the desired sign would be circular.

## Reproduction

    python -m unittest tests.test_q6_qat_cap_coherence_selection -v
    python scripts/audits/q6_qat_cap_coherence_selection.py --output q6_qat_cap_coherence_selection.json
