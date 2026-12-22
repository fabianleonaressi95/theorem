# Q6 and Kitaev CSS codes on the cubical 6-cube — v0.1

## Scope

This audit continues the existing Q6–Kitaev/topological-code programme. It does not reintroduce the surface code as a generic analogy. It asks a precise question: what code is obtained if the known cubical cell structure of the 6-cube is used directly in Kitaev's chain-complex/CSS construction?

Use the standard cubical 6-cube, whose 1-skeleton is the Q6 graph. Its cell counts are

| degree | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cells | 64 | 192 | 240 | 160 | 60 | 12 | 1 |

The boundary maps are over F_2. Their ranks are

| boundary map | d1 | d2 | d3 | d4 | d5 | d6 |
|---|---:|---:|---:|---:|---:|---:|
| rank | 63 | 129 | 111 | 49 | 11 | 1 |

These are exact finite-combinatorial quantities. The cubical identities d_k d_(k+1)=0 hold.

## 1. Kitaev 1-form code: qubits on edges

Put one qubit on each of the 192 edges. Let the X-check matrix be H_X=d1 (vertex stars) and the Z-check matrix be H_Z=d2^T (square-face plaquettes). The CSS commutation condition is

\[H_X H_Z^T=d_1d_2=0.\]

The independent check ranks are rank(H_X)=63 and rank(H_Z)=129. Hence

\[k=n-\operatorname{rank}H_X-\operatorname{rank}H_Z=192-63-129=0.\]

Equivalently, H_1 of the cubical 2-skeleton is zero: ker(d1)/im(d2)=0. Thus the direct edge-qubit Kitaev code on the full Q6 cubical 2-skeleton encodes **no logical qubits**.

This is a useful negative result. The Q6 graph's 192 edges and 240 squares do give a valid CSS stabilizer construction, but the unmodified full 2-skeleton is not a topological memory with a nontrivial encoded sector.

## 2. The 111-dimensional H2 sector is not automatically a code

The 2-skeleton has

\[\dim H_2(Q_6^{(2)};\mathbb F_2)=240-\operatorname{rank}d_2=240-129=111.\]

This number is real and exact, but it must not be misread as 111 protected logical qubits. Once the 160 three-cells are attached, their boundary map has rank 111 and kills this entire H2:

\[\dim H_2(Q_6^{(3)};\mathbb F_2)=240-129-111=0.\]

The dual 2-form CSS placement, with qubits on the 240 square faces, X checks induced by edges and Z checks induced by 3-cells, therefore also has

\[k=240-129-111=0.\]

Interpretation: H2=111 is a 2-skeleton feature. The 3-cell checks remove it in the full cubical complex. To turn it into a protected sector one would have to specify a different boundary condition, relative chain complex, puncture/defect set, or altered incidence structure, and then recompute the logical quotient.

## 3. Do not identify this code with the 64-dimensional Q6 vertex space

There are two different Hilbert spaces in play:

- The recent logical-qubit extraction uses the 64 computational basis states |x>, x in F_2^6, so C[Q6] is a six-qubit Hilbert space. A chosen pair (v,chi), chi(v)=1, gives C^32 tensor C^2 and Pauli operators X_v,Z_chi.
- The Kitaev edge code above has 192 physical qubits and Hilbert-space dimension 2^192. The face-qubit dual construction has 240 physical qubits.

The first is an exact factorization of a 64-dimensional vector space; the second is a stabilizer code built from cell incidence. There is currently no encoding isometry, chain map, or locality-preserving intertwiner identifying them. The factor-imbalance operator D=P_L-P_R acts on the 64-state vertex Hilbert space; it cannot be called a Kitaev boundary observable on the 192-edge code without such a map.

## 4. Where the Kitaev boundary construction must enter

The negative result above concerns the unmodified full cubical complex and its ordinary absolute homology. It does **not** rule out a code from Q6 with boundaries or defects. The next mathematically meaningful construction is to choose explicit disjoint rough/smooth boundary cell sets (or a relative pair (X,A)), form the corresponding relative CSS chain complex, and compute the logical quotient and distance.

That choice must be operational rather than named after the desired answer. In particular:

1. Define the boundary subcomplexes and which star/plaquette checks are removed or retained.
2. Build the relative boundary matrices and verify CSS commutation exactly.
3. Compute k from the appropriate relative homology, not from a sector count such as 7_L or 7_R.
4. Enumerate minimum-weight representatives to obtain code distance.
5. Only then test whether the L/R exchange acts on the code and whether a boundary selector commutes with the logical Pauli algebra.

This preserves the useful part of the Dennis–Kitaev–Landahl–Preskill framework: rough/smooth boundaries are defined by the allowed check operators and by which error chains may terminate, not by an analogy between two labels.

## 5. Relation to the current Q6 programme

| Existing object | What this audit establishes | What remains open |
|---|---|---|
| Q6 graph and square complex | Exact cubical incidence ranks and chain identities | A nontrivial relative/boundary code |
| (v,chi) logical pair on C[Q6] | Exact one-qubit factorization conditional on the pair | Protected code subspace and distance |
| D=P_L-P_R | Its known action remains confined to the 64-state vertex space | A mapped, coherence-preserving boundary selector |
| Kitaev CSS construction | Direct edge and face placements on the full cube both have k=0 | Boundary/defect construction with k>0 |

## 6. Epistemic status

- **PROVED (finite cubical algebra):** cell counts, boundary ranks, d^2=0, H1 of the 2-skeleton is zero, H2 of the 2-skeleton has dimension 111, and the 3-cell boundaries kill that H2.
- **EXACT_CERTIFICATE (implementation intended):** the audit script computes all boundary ranks over F_2 by bitset Gaussian elimination and checks the chain identities.
- **PROVED (CSS parameter count):** the direct edge-qubit code and the full 3-skeleton face-qubit dual code each have k=0.
- **OPEN:** any nontrivial Q6 rough/smooth relative code, its distance, an encoding from C[Q6], and a physical interpretation of D as a boundary measurement.
- **Not claimed:** Q6 is a toric-code phase, Q6 already supports a protected logical qubit, or the 7_L/7_R sectors are anyon or boundary sectors.

## Reproducibility

`scripts/audit_q6_kitaev_cubical_css.py` and `tests/test_q6_kitaev_cubical_css.py` are added. They have not been executed in the repository environment; no test PASS is claimed in this note. The ranks above follow from exact F_2 cubical boundary algebra.