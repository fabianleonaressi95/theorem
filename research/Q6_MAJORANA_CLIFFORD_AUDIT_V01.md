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


## Constructive joint model follow-up (v0.2)

A separate exact finite-dimensional construction now tests the alternative suggested
by the conditional no-go: allow the five sector observables to fail to commute with
the full Majorana algebra, while preserving the logical qubit.

Take
\[
\mathcal H=\mathbb C^8\otimes\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2
\cong\mathbb C^{64}.
\]
The first factor carries the irreducible six-generator \(Cl_6\) representation.
Dress each Majorana generator by a diagonal Pauli \(Z\)-word on the next two
qubits; these dressings commute pairwise, so the six dressed generators still
satisfy the exact Clifford relations. The final qubit is untouched.

Choose five commuting involutions: three independent diagonal Pauli observables
inside the 8D spinor factor and one on each dressing qubit. Their joint eigenspaces
give exactly 32 sectors of dimension 2. Define logical \(X_L,Z_L\) as Pauli
operators on the untouched final qubit. They commute with all five sector
observables and all six dressed Majoranas.

At least one Majorana fails to commute with the sector observables. This is
intentional: the construction escapes the earlier commutant-only obstruction
without contradicting it.

### Epistemic status

- **EXACT_CONSTRUCTIVE_MODEL:** six Clifford generators, five independent
  commuting sector observables, 32 two-dimensional sectors, and a preserved
  logical Pauli pair coexist on \(\mathbb C^{64}\).
- **NOT YET PROVED:** that these operators arise canonically from the Q6 cube,
  the previously certified CSS code \([[192,1,6]]\), or its antipodal logical
  operators.
- **OPEN:** identify the five involutions with the actual Q6 syndrome
  construction and identify the final two-dimensional factor with the
  previously found logical qubit by an explicit intertwiner.
- **OPEN:** derive the Fano factor 12 and the 900 DQI resource correspondence.

The construction is an existence witness, not a physical Majorana device,
not a topological-superconductor claim, and not a semantics-preserving DQI
circuit reduction.
