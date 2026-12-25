# T386.7 — Explicit exchange-equivariant chain map B7 to Q6

## Main result

There is an explicit rational chain map from the weighted sheaf-chain complex of the heptagonal bipyramid to the cellular chain complex of the cubical 2-skeleton Q6. It is equivariant for pole exchange on B7 and block exchange on Q6, and it sends the fundamental degree-two class to a nonzero anti-invariant class.

This is a **chain-level existence certificate**, not a local simplicial map, a cellular approximation with prescribed geometric locality, or a Hodge isometry.

## 1. Target anti-invariant cycle

Let c012 be the oriented boundary of the 3-cube in Q6 with free axes 0,1,2, all other coordinates fixed to zero. Although the 3-cell itself is not part of the 2-skeleton, its boundary is a legitimate 2-chain:
\[
c_{012}=\partial[0;0,1,2]\in C_2(Q_6).
\]
Let S exchange the two blocks of three coordinates and set
\[
z=c_{012}-S(c_{012})
=\partial[0;0,1,2]-\partial[0;3,4,5].
\]
The two cube boundaries have disjoint supports. Hence z is nonzero, has 12 nonzero square coefficients, and
\[
\partial_2z=0,\qquad Sz=-z.
\]
Because Q6 is a 2-dimensional complex, C3(Q6)=0, so
\[
H_2(Q_6;\mathbb Q)=\ker\partial_2.
\]
Consequently [z] is a nonzero anti-invariant homology class. Under the standard cellular inner product it is also a harmonic degree-two representative.

## 2. Chain map from the heptagonal bipyramid

Use the oriented bases fixed in T386.3:
\[
U_i=[A,v_i,v_{i+1}],\qquad L_i=[B,v_{i+1},v_i].
\]
The fundamental cycle is
\[
\Gamma_{B_7}=\sum_{i=0}^6(U_i+L_i).
\]
Pole exchange J satisfies J(U_i)=-L_i, J(L_i)=-U_i, and therefore J\Gamma_{B_7}=-\Gamma_{B_7}.

Define Fstd on cellular chains by:
- F0 sends every vertex to the block-swap-fixed origin of Q6;
- F1=0;
- F2(U0)=z/2, F2(L0)=z/2, and F2(Ui)=F2(Li)=0 for i=1,...,6.

This is a chain map:
\[
\partial_1F_1=F_0\partial_1,\qquad
\partial_2F_2=F_1\partial_2,
\]
because every image of a 2-face is a 2-cycle and all vertices have the same image. It is exchange-equivariant:
\[
S_kF_k=F_kJ_k,\qquad k=0,1,2.
\]
Moreover F2(\Gamma_B7)=z. Thus the induced map sends the generator of H2(B7;Q) to the nonzero odd class [z] in H2(Q6;Q).

## 3. Compatibility with the original weighted sheaf

Let D0,D1 be exactly the weighted coboundary matrices of T386.3, and let Ak be its diagonal gauge matrices:
\[
(A_0)_{v,v}=q_v^{-1},\quad
(A_1)_{e,e}=(q_uq_v)^{-1},\quad
(A_2)_{f,f}=(q_uq_vq_w)^{-1}.
\]
The ordinary cellular boundaries and weighted sheaf-chain maps satisfy
\[
\partial_1 A_1^{-1}=A_0^{-1}D_0^T,\qquad
\partial_2 A_2^{-1}=A_1^{-1}D_1^T.
\]
Set Tk=Ak^{-1} and Fk=Fstd Tk. Then
\[
\partial_k^{Q_6}F_k=F_{k-1}D_{k-1}^T.
\]
The gauge matrices commute with pole exchange because qA=qB and ring weights are fixed. Therefore the weighted chain map remains equivariant.

The weighted fundamental cycle is T2^{-1}\Gamma_B7, and its image under F2 is exactly z.

## 4. Hodge interpretation and limits

The chain map induces a nonzero map
\[
H_2(B_7;\mathbb Q)\longrightarrow H_2(Q_6;\mathbb Q)
\]
whose image lies in the -1 eigenspace. By finite-dimensional Hodge theory, these homology classes have unique harmonic representatives for any fixed positive definite inner products. With the standard cubical metric, z itself is harmonic.

This does **not** imply that F intertwines the Hodge Laplacians or is an isometry. The explicit F2 is deliberately nonlocal (all degree-one chains map to zero). A geometrically local simplicial/cellular map and a Laplacian-intertwining map are stronger, separate problems.

It also does not identify the one-dimensional odd harmonic space of B7 with all 58 odd harmonic dimensions of Q6: it selects one nonzero line inside that 58-dimensional sector.

## 5. Exact audit

The companion script scripts/audits/q6_b7_q6_equivariant_chain_map.py verifies over Q:
- the weighted and ordinary B7 chain identities and gauge relations;
- the Q6 cubical boundary identity ∂1∂2=0;
- z≠0, ∂2z=0, and Sz=-z;
- all chain-map identities for F;
- all exchange-equivariance identities;
- the weighted fundamental class maps exactly to z.

## Epistemic status

- **EXACT_CERTIFICATE:** explicit equivariant chain map and nonzero odd homology image for the stated cellular complexes.
- **HODGE CONSEQUENCE:** the target class has a unique harmonic representative under any fixed positive definite metric; with the standard cubical metric, the cycle z itself is harmonic.
- **OPEN:** local/geometric realization, Hodge-Laplacian intertwining, a chain map compatible with the BGTD connection, and the torsionful Bochner-Weitzenböck identity.
