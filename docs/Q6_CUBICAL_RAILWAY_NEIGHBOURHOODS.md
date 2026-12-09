# Q6 cubical railway candidate: explicit initial-segment neighbourhoods

**Status: exact cubical block/handle model and H0 maps certified; not yet a full Adiprasito métro.**

## 1. Geometric model

Use the already constructed genus-129 handlebody
\[
H=\bigcup_{v\in V(Q_6)} B_v\;\cup\!
\bigcup_{e\in E(Q_6)} h_e,
\qquad h_e\cong D^2\times[0,1],
\]
where each (B_v) is a 3-ball and the two end disks of (h_e) attach to the two distinct port disks on the corresponding vertex balls. There are 64 balls and 192 handles. The core graph is Q6.

Fix the six-bit reflected Gray order (v_1,\ldots,v_{64}). For each proper nonempty initial segment
\[
W_r=\{v_1,\ldots,v_r\},\qquad 1\le r\le63,
\]
cut every handle joining (W_r) to its complement at its product midpoint (D^2\times\{1/2\}).

Define (N_{W_r}) as the union of:
- the complete vertex balls (B_v) for (v\in W_r);
- complete handles whose two endpoints lie in (W_r);
- the selected-side half (D^2\times[0,1/2]) of every crossing handle.

Define (C_{W_r}\subset H) symmetrically from the complementary vertex balls, handles internal to the complement, and the other halves of crossing handles. The two pieces meet along the midpoint disks of crossing handles and cover H.

The product structure gives explicit strong deformation retractions:
\[
N_{W_r}\searrow Q_6[W_r],\qquad
C_{W_r}\searrow Q_6[V(Q_6)\setminus W_r].
\]
A crossing half-handle is a collar/stub attached to one vertex ball and does not add a graph edge to either retract. A same-side handle retracts to its core edge. Thus these are actual regular-neighbourhood pieces in the cubical handlebody model, not merely abstract graph substitutes.

## 2. Exact finite certificate

Script: `scripts/audits/q6_cubical_railway_neighbourhoods.py`.

For every one of the 63 proper nonempty prefixes, it checks:
- all 64 vertices and 192 Q6 handles are accounted for;
- every crossing handle is split into two product half-handles;
- (Q_6[W_r]) is connected;
- (Q_6[V\setminus W_r]) is connected;
- exact edge partition into (E(W,W)), (E(X,X)), and (E(W,X));
- first Betti numbers (\beta_1=|E|-|V|+1) for both connected retracts.

Since the ambient double (M=D(H)) is connected, both inclusions
\[
N_{W_r}\hookrightarrow M,\qquad C_{W_r}\hookrightarrow M
\]
induce injections on (H_0(-;\mathbb Q)). This is exactly the homological degree required by (5′)–(6′) for (d=4,k=2).

## 3. What this does and does not settle

This improves the previous graph-only screen: the prefix and complement are now realized as explicit codimension-zero PL pieces in the ball/1-handle decomposition, with specified midpoint interfaces and deformation retractions.

It is still **not** a complete hereditary octavian railway/métro certificate. In particular:
- Condition (2), the regular-neighbourhood condition on (partial H), needs an explicit boundary trace/collar triangulation.
- Condition (3) requires the local (U_w) and its complement in the relevant vertex links, plus the required homotopy equivalences.
- Hereditary compatibility must be recursively verified in those links.
- Condition (4), the degree-two envelope identity (\mathcal A^2(U)=\mathcal A^2(\Delta)), is an algebraic/stress computation and has not been shown.
- The codimension-zero embedding and the precise railway/tabula identifications must be matched to the paper's definitions in the chosen triangulation.

Accordingly the certified result is: **the cubical candidate satisfies the H0 part of octavianity for all initial segments**, not that it is already a hereditary octavian métro.
