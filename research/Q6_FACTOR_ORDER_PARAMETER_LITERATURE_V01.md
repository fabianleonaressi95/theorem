# Q6 factor-imbalance order parameter and literature comparison — v0.1

## 1. Canonical algebraic candidate

On the computational basis of C[Q6] = C^8 tensor C^8, write |x_L,x_R>, with x_L,x_R in F_2^3. Define projectors

P_L = sum_{x_L != 0, x_R} |x_L,x_R><x_L,x_R|,
P_R = sum_{x_L, x_R != 0} |x_L,x_R><x_L,x_R|,

and the factor-imbalance operator

D = P_L - P_R.

This construction uses only the declared split T_L plus T_R. It is invariant under GL(3,2)_L x GL(3,2)_R and odd under L/R exchange. Its eigenvalues are +1 on 7_L, -1 on 7_R, and 0 on the origin plus the 49 mixed states. Therefore

Tr(D)=0, with multiplicities dim(E_+)=7, dim(E_-)=7, dim(E_0)=50.

For a normalized state |psi>, the order parameter is

m_D = <psi|D|psi> = p_(7_L) - p_(7_R).

It is an algebraically defined sector-imbalance observable. It is not yet a physical observable until a realization and measurement protocol for the Q6 basis are specified.

## 2. Explicit bias Hamiltonian and its limitation

A minimal symmetry-breaking perturbation is H_b = -h D. Under L/R exchange, D maps to -D, so the Hamiltonian is covariant if h maps to -h. For h>0 the 7_L sector is energetically preferred over 7_R; for h<0 the preference reverses. But the selected eigenspace is seven-dimensional, not a unique pair (v,chi), and the 50-dimensional zero sector is not split by this term.

More importantly, for a minimum-support logical pair in the left factor, X_v|x_L,x_R>=|x_L+v,x_R>. At the origin, D|0,0>=0 while D X_v|0,0>=|v,0>, so [D,X_v]|0,0>=|v,0> is nonzero. The same holds for a right-localized translation. D commutes with diagonal character operators Z_chi, but it does not commute with the logical X translation. Thus measuring or energetically coupling D is not a nondemolition measurement of the full candidate qubit algebra; it can disturb the X coherence.

**Conclusion:** D is a valid symmetry-odd order parameter and a candidate bias term, but it does not, by itself, select a protected logical-qubit subsystem. This is the key negative result of the audit.

## 3. Comparison with established literature

### Stabilizer and symplectic quantum error correction

Gottesman's stabilizer formalism (arXiv:quant-ph/9705052) identifies encoded qubits through commuting stabilizer constraints and pairs of logical Pauli operators in the symplectic normalizer. The binary symplectic commutation form determines whether logical X and Z anticommute. Our pair X_v,Z_chi satisfies the single-qubit anticommutation relation when chi(v)=1, but the present construction has not supplied a stabilizer subgroup, a code subspace, a distance, or an error-correction condition. Consequently C[Q6] ~= C^32 tensor C^2 is an exact Hilbert-space factorization, not yet a protected [[n,k,d]] encoding.

### Surface-code boundaries

Dennis, Kitaev, Landahl and Preskill, Topological quantum memory (J. Math. Phys. 43, 4456 (2002), arXiv:quant-ph/0110143), show how rough and smooth boundaries are defined operationally by different boundary check operators. Logical Z and X are represented by chains connecting corresponding boundary components, and their protection follows from the stabilizer/homology structure. This is stronger than naming two algebraic factors: a boundary type changes which error chains can terminate and which logical operators survive. Q6 currently has no specified 2-complex with boundary checks or relative homology realizing T_L and T_R as rough/smooth boundaries.

### Symmetry breaking and order parameters

The standard symmetry-breaking framework requires an order parameter odd under the symmetry and a mechanism selecting a state or phase. Here D supplies a finite-dimensional algebraic candidate, and h is an explicit symmetry-breaking field. Since dim C[Q6]=64 is finite, a nonzero <D> under H_b is explicit bias, not evidence of spontaneous symmetry breaking or a thermodynamic phase transition. A finite-system SSB protocol would require additional dynamical and preparation assumptions.

## 4. What a genuine physical identification must add

1. A physical realization of the 64 basis states and an operational measurement corresponding to P_L and P_R.
2. A Hamiltonian or boundary-check model whose symmetry action is specified and whose coupling to D can be measured.
3. A compatibility test: either the selector must commute with the candidate logical Pauli algebra on the code space, or its induced logical disturbance must be quantified and shown correctable.
4. A stabilizer/subsystem-code structure, including code space, gauge group if applicable, logical normalizer, and distance/noise model, if the claim is a protected qubit.
5. An independently calibrated exchange-odd field h or measured m_D, not defined circularly by whichever branch one wants to select.

## 5. Epistemic status

- **PROVED (finite algebra):** D is exchange-odd, GL(3,2)_L x GL(3,2)_R invariant, with spectrum +1 (7), -1 (7), 0 (50).
- **PROVED (finite algebra):** D commutes with Z_chi but fails to commute with the localized X_v translation; therefore it is not a nondemolition selector for the full candidate qubit pair.
- **CONDITIONAL:** H_b=-hD biases the 7_L versus 7_R sector according to the sign of h.
- **OPEN:** physical realization, actual boundary observable, a protected code subspace, and a coherence-preserving selection mechanism.

## References

1. D. Gottesman, *Stabilizer Codes and Quantum Error Correction*, PhD thesis (1997), arXiv:quant-ph/9705052.
2. E. Dennis, A. Kitaev, A. Landahl, J. Preskill, *Topological quantum memory*, J. Math. Phys. 43, 4456–4505 (2002), arXiv:quant-ph/0110143.
3. Stanford QEC notes, *Symplectic structure of the Pauli group*, for the binary symplectic commutation convention.
4. Stanford Encyclopedia of Philosophy, *Symmetry and Symmetry Breaking*, for the distinction between explicit and spontaneous symmetry breaking.

## Reproducibility

The finite audit and unit tests encode the spectrum and the commutation obstruction. They are committed but not executed in the repository environment; no computational PASS is claimed.