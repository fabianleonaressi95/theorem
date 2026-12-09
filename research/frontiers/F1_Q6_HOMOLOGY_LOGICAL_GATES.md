# F1 — Q6 homology and logical-gate hierarchy

**Status:** literature crosswalk + proposed finite-complex research task. No new gate-classification theorem is claimed.

## Source motivation

A seminar announcement in the supplied 2026-12-02 group scrape describes a *chain map hierarchy* for logical Pauli, Clifford, and higher Clifford-hierarchy operations on qLDPC codes. It encodes logical operations through homology classes in a family of chain complexes, extending the chain-complex description of Pauli logicals. The post reports a constant-depth Clifford implementation on the two logical qubits of the 2D toric code. The scrape supplies no paper link or full bibliographic metadata; identify the source before citing a formal result.

## Q6 starting data

For the six-dimensional hypercube graph Q6:
- vertices: 64;
- edges: 192;
- degree: 6;
- square 2-faces: 240;
- graph cycle rank: 192 − 64 + 1 = 129.

These graph counts do not by themselves specify a full cubical chain complex in every dimension. The chosen cellulation, boundary maps, coefficient ring, and boundary conditions must be stated.

## Mathematical setup

Choose a cubical cell complex X and coefficient ring R. Define
\[
C_k(X;R),\qquad \partial_k:C_k\to C_{k-1},
\qquad \partial_{k-1}\partial_k=0.
\]
Then
\[
H_k(X;R)=\ker\partial_k/\operatorname{im}\partial_{k+1}.
\]

A chain map f:C_*(X;R)→C_*(X;R) satisfies
\[
\partial_k f_k=f_{k-1}\partial_k.
\]
It induces maps on homology. Chain homotopy, rather than equality of chain maps, may be the appropriate equivalence relation for logical operations.

## Proposed Q6 programme

1. Fix whether the model is the graph Q6, its square-filled 2-skeleton, or the full 6-cube cell complex. Do not mix their homology.
2. Construct boundary matrices with explicit orientations and verify ∂²=0 exactly over Z and over the intended finite field.
3. Compute homology/cohomology, including torsion where relevant; record Betti numbers only after the complex is fixed.
4. Define candidate logical X/Z classes and their pairing.
5. Define allowed chain maps and determine which preserve the code space, stabilizer relations, and logical pairing.
6. Determine whether composition, chain homotopy, and induced homology maps reproduce any level of the Clifford hierarchy.

## Falsifiable checks

- Exact integer/rational verification of ∂²=0.
- Rank-nullity and homology dimensions independently checked by two implementations.
- For each proposed gate, verify preservation of the stabilizer submodule and commutation/braiding pairing.
- Compare induced action on logical operators with an explicit matrix representation on the encoded subspace.

## RGS correspondence: open

**RGS-HYPOTHESIS:** the Q6 cubical complex may provide a finite combinatorial carrier for a logical-operation hierarchy.

**Not established:** that existing Q6 graph/cell data define a quantum error-correcting code with the required parameters; that a particular chain-map hierarchy is present; or that RGS–PSU sheets represent logical sectors.

## Deliverables

A source-identified literature note, exact boundary matrices, homology certificate, chain-map examples, and tests. Only after these pass should a theorem card be proposed.
