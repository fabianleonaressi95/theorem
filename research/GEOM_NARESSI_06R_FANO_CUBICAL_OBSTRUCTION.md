# GEOM-NARESSI-06R — Fano symmetry versus cubical Q6 adjacency

## Question

Can the full two-channel Fano linear group act by automorphisms of the standard cubical Q6 graph while preserving the one-bit edges used by the 06Q defect certificate?

## Exact setup

Write the 64 vertices as V = F_2^6 = F_2^3 \oplus F_2^3. The standard cubical graph has edges
\[
\{x,x+e_i\},\qquad i=1,\ldots,6,
\]
where e_i are the six standard basis vectors. Its adjacency differences are exactly the six weight-one vectors.

The natural channelwise Fano group is
\[
G_F=GL(3,2)\times GL(3,2),
\]
acting block-diagonally on V. Its order is
\[
|G_F|=168^2=28224.
\]

## Theorem — exact linear stabilizer of cubical adjacency

For A in GL(6,2), the following are equivalent:

1. A is an automorphism of the standard cubical graph fixing 0;
2. A permutes the six weight-one vectors;
3. A is a 6-by-6 permutation matrix.

**Proof.** A linear map sends the edge {0,e_i} to {0,Ae_i}. If it preserves adjacency, each Ae_i has Hamming weight one. Since A is invertible, its six columns are distinct, so they are exactly the six standard basis vectors. Thus A is a permutation matrix. Conversely, every coordinate permutation preserves Hamming distance and hence the cubical graph. QED.

Therefore
\[
GL(6,2)\cap Aut(Q_6,0)\cong S_6,
\qquad |S_6|=720.
\]

## Fano/cube intersection

For a block-diagonal element A=(A_L,A_R) in GL(3,2) x GL(3,2), preserving the six cube directions requires each 3-by-3 block to permute its three standard basis vectors. Each block must therefore lie in S_3.

Hence
\[
G_F\cap Aut(Q_6,0)=S_3\times S_3,
\qquad |G_F\cap Aut(Q_6,0)|=36.
\]

If one additionally allows exchange of the two six-state channels, the corresponding subgroup has order 72:
\[
(S_3\times S_3)\rtimes C_2.
\]

This is a strict obstruction: the full Fano group GL(3,2), of order 168 in each channel, is not a symmetry group of the standard cubical adjacency.

## Consequence for the 06Q defect

The 06Q construction is an exact Z2 connection on the cubical Q6 1-skeleton with one selected negative edge. It is not legitimate to call that connection Fano-equivariant under the full GL(3,2) x GL(3,2) action: most Fano linear transformations do not preserve the cubical edges on which the cochain is defined.

The obstruction does **not** rule out a Fano-equivariant transport model. It says that such a model must change at least one ingredient:

- replace the standard cubical 1-skeleton by an incidence graph preserved by the Fano action;
- define transport on a different Fano-compatible cell complex over the same 64 states;
- or restrict the symmetry to S3 x S3 (or the channel-swapping extension of order 72).

Averaging the one-edge defect over the full cubical automorphism orbit is not a shortcut to a nontrivial invariant connection: the orbit contains all 192 edges, and its mod-2 sum is the all-edge cochain. Each square has four boundary edges, so its curvature is zero; moreover the all-edge cochain is the coboundary of the vertex parity function. The averaged connection is therefore exact and has trivial loop holonomy.

## Epistemic status

- **PROVED:** the linear automorphism group of the cubical graph fixing zero is S6.
- **PROVED:** its intersection with the channelwise Fano group is S3 x S3, order 36.
- **PROVED:** the channel-exchange extension has order 72.
- **EXACT_CERTIFICATE:** the accompanying standard-library script enumerates GL(3,2), checks all 168 matrices, and verifies the six-element adjacency stabilizer in each channel.
- **OPEN:** construction of a different Fano-compatible Q6 cell complex and a nontrivial equivariant Z2 local system on it.
- **OPEN:** an intertwiner from that local system to the Majorana/Spin^c logical action.

## Reproducibility

Run:
```bash
python scripts/audit_geom_naressi_06r_fano_cube_obstruction.py
```
