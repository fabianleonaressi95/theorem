# Q6 cap-geometry preparation and throat-coupling audit

**Scope.** This audit studies a candidate preparation Hamiltonian on the 14 cap vertices of Q6. It is a finite-dimensional toy model. The cap graph is constructed independently of the response operator. No physical PSU throat Hamiltonian or QAT microphysics is derived.

## 1. Exact cap graph

For the cap sets
\[
W_+ = \{v: |v|\geq 5\},\qquad W_- = \{v: |v|\leq 1\},
\]
the induced graph has 14 vertices and 12 edges. It is the disjoint union of two stars, each isomorphic to \(K_{1,6}\). The positive-cap center is the weight-six vertex 63 and its six weight-five neighbors; the negative-cap center is vertex 0 and its six weight-one neighbors.

This graph statement is **EXACT** by direct enumeration of the Q6 adjacency relation.

## 2. Internal cap Hamiltonian

Define
\[
H_{\rm cap}=-A(Q_6[W_+\cup W_-]).
\]
Each star has lowest eigenvalue \(-\sqrt 6\). Its normalized Perron ground state has center amplitude \(1/\sqrt 2\) and each leaf amplitude \(1/\sqrt{12}\). Since the two stars are disconnected, the global ground eigenspace is two-dimensional. Thus the internal cap geometry selects coherent local states, but does not select a unique global superposition or relative phase between caps.

The equal incoherent mixture of the two local ground-state projectors is also reported. It preserves local coherence within each star while removing inter-cap coherence. This distinguishes *intra-cap* coherence from *inter-cap* coherence.

## 3. Throat-coupled candidate

We add the explicit model term
\[
H_{\rm throat}(\tau)=-\tau
 (|0\rangle\langle63|+|63\rangle\langle0|),\qquad
H_{\rm prep}(\tau)=H_{\rm cap}+H_{\rm throat}(\tau).
\]
For positive \(\tau\), the lowest state of this finite matrix is antipodally even. The audit scans positive \(\tau\) values and evolution times, evaluating the existing linear-response operator \(K_t\) on the ground state. It separately records the zero-throat even and odd states and the incoherent two-cap mixture.

The throat term is a **candidate ansatz**, not a consequence of PSU geometry. In particular, identifying \(\tau\) with a physical PSU coupling is **OPEN**.

## 4. Robustness and epistemic status

The JSON output records the full time/coupling grid rather than assuming a sign. A sign-stability statement is made only for the finite grid actually evaluated; it is not a theorem for all times or couplings.

- **EXACT:** induced cap graph, its two-star decomposition, and the isolated-star ground-state amplitudes.
- **NUMERIC:** response expectations, throat-coupled ground states, and finite-grid robustness checks for the stated toy Hamiltonian.
- **OPEN:** physical origin of the throat term, PSU-sheet-to-Q6 mapping, and QAT microphysics.
- **Not claimed:** a universal positive polarization law, physical irreversibility, gravity, inertia, or a hardware qubit.

## Reproduction

\`\`\`bash
pytest -q tests/test_q6_qat_cap_groundstate_throat.py
python scripts/audits/q6_qat_cap_groundstate_throat.py --output q6_qat_cap_groundstate_throat.json
\`\`\`
