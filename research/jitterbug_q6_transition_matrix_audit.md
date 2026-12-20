# Jitterbug–incidence–Q6 transition matrix audit

**Status:** exact dimension and homology audit; proposed transition maps remain OPEN.
**Scope:** C60 polyhedral cell complex, the 12-vertex Kathara complex already used in the repository's C60–Q6 bridge, and the 2-skeleton of the six-cube Q6. This is not a claim that Stuart's particular mosaic sequence has been reconstructed as these three complexes.

## 1. Three chain complexes and their dimensions

Use cellular chain groups over Q:
\[
C_2(X)\xrightarrow{\partial_2^X}C_1(X)
\xrightarrow{\partial_1^X}C_0(X).
\]

The existing exact audit scripts/audit_c60_q6_bridge.py reconstructs the integer boundary matrices and computes ranks over Q.

| Complex | cells (C0,C1,C2) | rank ∂1 | rank ∂2 | Betti (β0,β1,β2) |
|---|---:|---:|---:|---:|
| C60 truncated-icosahedron surface | (60,90,32) | 59 | 31 | (1,0,1) |
| Kathara comparison complex | (12,21,10) | 11 | 10 | (1,0,0) |
| Q6 square 2-skeleton | (64,192,240) | 63 | 129 | (1,0,111) |

All three satisfy ∂1∂2=0. The Q6 row is specifically its **2-skeleton** (64 vertices, 192 edges, 240 squares), not the full six-dimensional cube complex with its 160 three-cells and higher cells.

## 2. Required transition matrices

A cellular chain map P:C_*(C60)→C_*(K) has components

\[
P_0\in M_{12\times60}(\mathbb Q),\quad
P_1\in M_{21\times90}(\mathbb Q),\quad
P_2\in M_{10\times32}(\mathbb Q).
\]

It must satisfy the two commuting-square equations

\[
\boxed{\partial_1^K P_1=P_0\partial_1^{C60}},
\qquad
\boxed{\partial_2^K P_2=P_1\partial_2^{C60}}.
\]

A chain map R:C_*(K)→C_*(Q6²) has

\[
R_0\in M_{64\times12},\quad
R_1\in M_{192\times21},\quad
R_2\in M_{240\times10},
\]

with the analogous chain identities. The composite has dimensions

\[
T_i=R_iP_i:
\quad
T_0\in M_{64\times60},\;
T_1\in M_{192\times90},\;
T_2\in M_{240\times32}.
\]

A direct chain map S:C_*(C60)→C_*(Q6²), if constructed, has exactly these same three matrix dimensions and must satisfy

\[
\partial_1^{Q6}S_1=S_0\partial_1^{C60},\qquad
\partial_2^{Q6}S_2=S_1\partial_2^{C60}.
\]

**Important:** matrix dimensions are requirements, not evidence that a map exists with the desired geometric or symmetry properties. No entries are supplied for P, R, or S in this audit.

## 3. Exact obstruction to a homology-preserving factorisation through Kathara

The source and target homology computations give

\[
H_2(C60;\mathbb Q)\cong\mathbb Q,
\qquad
H_2(K;\mathbb Q)=0.
\]

Every chain map P:C_*(C60)→C_*(K) induces

\[
P_*:H_2(C60;\mathbb Q)\longrightarrow H_2(K;\mathbb Q)=0,
\]

so P_* is necessarily zero. Consequently every composite
\[
C_*(C60)\xrightarrow{P}C_*(K)\xrightarrow{R}C_*(Q6^{(2)})
\]
kills the fundamental homology class of the C60 sphere.

This is an exact no-go for a **homology-preserving** C60→Kathara→Q6 route. It is not a no-go for every chain map, and it is not a no-go for a direct C60→Q6 chain map.

## 4. Separate graph obstruction: no C60 adjacency embedding into the Q6 1-skeleton

The C60 graph contains 5-cycles (pentagonal faces). The Q6 Hamming graph is bipartite, so it contains no odd cycles. Therefore no injective vertex map
\[
V(C60)\hookrightarrow V(Q6)
\]
can preserve every C60 edge as a Q6 Hamming edge.

This graph obstruction is logically distinct from the homology obstruction above:
- graph embedding preserving all edges: impossible;
- chain map on cellular chain groups: not ruled out by graph bipartiteness alone;
- symmetry-equivariant or geometrically local chain map: still requires explicit construction and tests.

## 5. What can be said about Stuart's changing-incidence transformations

The literature audit supports a model in which each fixed-incidence stage has its own chain complex, and a reconnection stage requires a specified transition map or a correspondence between cell sets. A changing graph cannot be treated as one fixed graph without recording the event at which its incidence changes.

For a sequence of stages X0,…,Xm, the desired data are chain maps
\[
F^{(j)}_k:C_k(X_j)\to C_k(X_{j+1})
\]
satisfying
\[
\partial^{X_{j+1}}_kF^{(j)}_k
=F^{(j)}_{k-1}\partial^{X_j}_k.
\]

If a Stuart transition actually detaches and reconnects vertices, the relevant stage complexes and the map across the reconnection must be transcribed from the original diagram. The C60/Kathara/Q6 complexes above are a separate comparison test; they are not claimed to be Stuart's stages.

## 6. Transition matrix summary

| Proposed transition | Required data | Exact result now | Status |
|---|---|---|---|
| C60 → Kathara | P0,P1,P2 and chain identities | any induced H2 map is zero | **NO-GO** for preserving the sphere class |
| Kathara → Q6² | R0,R1,R2 and chain identities | dimensions fixed; no selected map in this audit | **OPEN** |
| C60 → Q6² direct | S0,S1,S2 and chain identities | no H2 dimension obstruction; no map constructed | **OPEN** |
| C60 graph → Q6 graph | injective edge-preserving vertex map | impossible by odd-cycle/bipartite obstruction | **NO-GO** |
| Stuart stage j → j+1 | source-derived incidence lists and F(j) | original transition not yet transcribed | **OPEN** |

## 7. Next mathematically valid step

Do not guess a 60-to-64 vertex assignment. First transcribe one specific Stuart transition from its original plate:
1. list vertices, edges, faces before the transition;
2. list vertices, edges, faces after it;
3. identify which vertices detach and reconnect;
4. define the induced correspondence on 0-, 1-, and 2-cells;
5. check the chain-map equations, or explicitly record why the transition is not a cellular map;
6. compute induced homology and symmetry stabilisers.

Only after one source-faithful transition passes this test should it be compared to the C60/Q6 transition matrices.

## 8. Provenance and epistemic labels

- **EXACT_CERTIFICATE:** C60/Kathara/Q6² cell counts, rational boundary ranks, Betti numbers, and ∂²=0, from the existing repository audit.
- **PROVED:** every C60→Kathara chain map kills H2, because the target H2 is zero.
- **PROVED:** no injective edge-preserving graph map C60→Q6 Hamming graph, because C60 has a 5-cycle and Q6 is bipartite.
- **OPEN:** explicit P, R, or direct S matrices with geometric meaning.
- **OPEN:** a Stuart stage-by-stage incidence transcription and corresponding transition maps.
- **NOT_CLAIMED:** no equivalence between the Stuart transformations and C60/Q6 has been established.

## Sources

- Repository exact audit: scripts/audit_c60_q6_bridge.py and tests/test_c60_q6_bridge.py.
- Incidence numbers and cellular boundary maps: https://internationalmeshingroundtable.com/assets/research-notes/imr31/2011-comp.pdf
- Cubical complexes and chain groups: https://academic.oup.com/gigascience/article/12/1/giad094/7479234
- Stuart/Clinton/Verheyen source audit: research/jitterbug_source_audit_stuart_clinton_verheyen.md.
