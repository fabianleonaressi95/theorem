# Q6 and Majorana modes: Clifford audit v0.1

## Exact algebraic connection

Six Majorana generators obey

\[
\gamma_i^\dagger=\gamma_i,\qquad
\{\gamma_i,\gamma_j\}=2\delta_{ij}I.
\]

The standard complex irreducible representation of \(Cl_6\) has dimension 8. Its 15 bivectors

\[
M_{ij}=\frac12\gamma_i\gamma_j,\qquad 0\leq i<j<6,
\]

are anti-Hermitian and satisfy the \(\mathfrak{so}(6)\) commutation relations. Thus \(\binom62=15=\dim\mathfrak{so}(6)\). This gives a genuine algebraic interpretation of the factor 15.

Six Majoranas form three complex fermionic modes, hence three independent occupation-parity bits, not five.

## Conditional obstruction for the Q6 syndrome decomposition

Assume a 64-dimensional representation factors as

\[
\mathbb C^{64}\cong\mathbb C^8_{\rm spinor}\otimes
\mathbb C^8_{\rm multiplicity},
\]

with the full \(Cl_6\) acting irreducibly on the first factor and trivially on the second. Any syndrome observable commuting with the full \(Cl_6\) action must act on the 8-dimensional multiplicity factor.

Five independent commuting binary observables require \(2^5=32\) nonempty joint eigenspaces, impossible in dimension 8. Thus the five CSS syndrome bits cannot all lie in this commutant under this particular tensor-factor ansatz.

This is an exact obstruction to the naive ansatz, not a no-go theorem for every Majorana realization.

## What is and is not proved

**Exact certificate:** six explicit Clifford generators; 15 bivectors; the \(\mathfrak{so}(6)\) commutators; three independent fermion parities; the conditional dimension obstruction.

**OPEN:** canonical identification of Majorana directions with Q6 axes; mapping the certified CSS \(X_L,Z_L\) to Majorana words; representing all five syndrome bits in a different Majorana construction; mapping bivectors to actual DQI resources; physical Majorana zero modes.

The factor 15 is structurally compatible with \(\mathfrak{so}(6)\), but this does not prove that the 900-resource factorization is Majorana-derived.

Run:
- \`python scripts/audit_q6_majorana_clifford.py\`
- \`python -m unittest tests.test_q6_majorana_clifford -v\`

Epistemic status: Clifford representation = EXACT_CERTIFICATE; identification with the specific Q6 CSS code = OPEN; DQI reduction = OPEN.
