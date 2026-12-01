# Q6 esagrammi, the seven-state sqrt(7) sector, and discrete Dirac

## Purpose and status

This note records an explicit finite construction linking the reference-relative decomposition of 64 hexagrams as 1+7+7+49, the adjacency spectrum of the 3-cube with K'un removed, the cubical Dirac/Hodge complex of Q6, and the McKean-Singer supertrace identity.

The combinatorial and algebraic statements below are exact. The heat supertrace is checked numerically in the accompanying audit. No claim is made that the seven-state spectral projector is already a symmetry sector of the full Q6 Dirac operator, or that this construction derives a physical SUSY or a Green-Kubo transport law.

## 1. Reference-relative hexagram split

Write the eight trigram states as T={0,1}^3, and choose the reference k=(1,1,1) (K'un under the convention used by the audit). A hexagram is an ordered pair (a,b) in T x T. Set T*=T\\{k}. Then

T x T = {(k,k)} disjoint-union (T* x {k}) disjoint-union ({k} x T*) disjoint-union (T* x T*),

with cardinalities

**64 = 1 + 7 + 7 + 49.**

The two seven-element sectors distinguish which trigram position differs from the reference. The 49-element sector is their Cartesian product.

## 2. Exact sqrt(7) spectrum after deleting K'un

Let B be the adjacency matrix of the induced graph on T*, with edges inherited from the 3-cube. Its exact characteristic polynomial is

**det(lambda I-B) = lambda (lambda-1)^2 (lambda+1)^2 (lambda^2-7).**

Thus +sqrt(7) and -sqrt(7) are exact eigenvalues. The polynomial projector onto their combined eigenspace is

**P7 = B^2(B^2-I)/42.**

It obeys P7^T=P7, P7^2=P7, rank(P7)=2, and B^2 P7=7P7.

This is the strong spectral appearance of sqrt(7) in the seven states. It is stronger than merely observing that the uniform vector in R^7 has norm sqrt(7).

There is an important limitation. If L7=D7-B is the combinatorial graph Laplacian, where D7 is the nonconstant degree matrix, then [P7,L7] is nonzero. The sqrt(7) eigenspace of adjacency is therefore not automatically a Laplacian eigenspace.

## 3. The 49 mixed states

On T* x T*, the natural Cartesian-product adjacency is A_M=B tensor I7 + I7 tensor B. The tensor projector P_M=P7 tensor P7 has rank four. On its range,

A_M^2 P_M = 14 P_M + 2(B tensor B)P_M.

This preserves the exact seven-state spectral data in a four-dimensional subspace of the 49 mixed states. It does not by itself imply invariance under every coupling to the other three sectors.

For the full 64-vertex cube graph, the cut edges between the four reference-relative sectors are:

| Sectors | Crossing edges |
|---|---:|
| reference / lower-seven | 3 |
| reference / upper-seven | 3 |
| lower-seven / mixed | 21 |
| upper-seven / mixed | 21 |
| **Total** | **48** |

The four-block decomposition is a partition of states, not a block-diagonal decomposition of the full cube adjacency or Dirac operator.

## 4. Cubical Dirac and Hodge operator on Q6

Use the standard cubical cell complex of I^6. A cell is encoded by a word in {0,1,*}^6, with * marking an oriented interval coordinate. The number of k-cells is N_k=binom(6,k) 2^(6-k), hence

(N0,...,N6)=(64,192,240,160,60,12,1).

Let partial_k:C_k -> C_(k-1) be the oriented cellular boundary, and let d_k=partial_(k+1)^T be the coboundary. The incidence matrices satisfy the exact integer identities partial_(k-1) partial_k=0.

The cube is contractible, so its Betti numbers are (1,0,0,0,0,0,0), and chi(Q6)=1. The boundary ranks are rank(partial_k)=(63,129,111,49,11,1), k=1,...,6.

Define D=d+d* and H=D^2=dd*+d*d. The McKean-Singer identity gives

**str(exp(-tH)) = chi(Q6) = 1, for t>0.**

The accompanying audit constructs the incidence matrices, checks partial^2=0 over the integers, and checks the heat supertrace numerically for several positive values of t.

## 5. Relation to Knill's framework

Knill's work on connection and Dirac matrices provides an adjacent framework: discrete Dirac operators, Hodge Laplacians, Green operators, and supertraces on finite complexes. The construction here uses the cubical cell complex directly. It should not be conflated with Knill's connection matrix, which is defined on simplices of a simplicial complex.

A natural next comparison is to take the barycentric subdivision of the cubical complex and construct its simplicial connection matrix there. One can then compare the cubical Hodge Green operator H-dagger, the simplicial connection inverse L^-1, and a dynamical resolvent (-A)^-1 entering a Green-Kubo expression. These are different operators. A relation between them requires an explicit chain map/intertwiner and a stated inner product.

References:
- Oliver Knill, Remarks about Connection and Dirac matrices, https://arxiv.org/abs/2601.18071
- Oliver Knill, Block Jacobi matrices, Barycentric limits and Manifolds, https://arxiv.org/abs/2601.10815
- Oliver Knill, On Graphs, Groups and Geometry, https://arxiv.org/abs/2205.14097

## 6. Exact results versus open questions

**Exact / structurally established:** reference-relative count 64=1+7+7+49; seven-vertex adjacency characteristic polynomial and P7; rank-four mixed projector; 48 crossing edges; cubical cell counts and exact chain-complex identity; contractibility, Betti numbers, Euler characteristic, and the McKean-Singer identity.

**Numerically audited:** heat supertrace for selected positive times.

**Still open:** a canonical weighted intertwiner between heptagonal/Gauss character data and the six Q6 coordinate directions; invariance of the sqrt(7) projector under the full Q6 Dirac/Hodge operator; a sector-compatible simplicial connection matrix after barycentric subdivision; a proven relation between L^-1, H-dagger, and a Green-Kubo resolvent; any physical SUSY, continuum limit, or transport interpretation.

Run the audit with: python audits/q6_esagrammi_dirac_knill.py
