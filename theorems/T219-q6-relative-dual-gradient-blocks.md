# T219 — Q6 relative barycentric dual blocks and gradient susceptibility

**Status:** exact combinatorial dual-chain certificate + exact local covariance identity. The result constructs the cubical barycentric dual incidence complex with relative boundary conditions. It is the next geometric/topological input for T210; it does not yet construct a metric-normalized primal/dual Hodge star.

## 1. Primal cubical carrier

Let (K=I^6) be the full cubical 6-ball, not merely its 2-skeleton. Its face numbers are
[
(f_0,ldots,f_6)=(64,192,240,160,60,12,1).
]
A (k)-face is encoded by its free coordinate set (Ssubset{1,ldots,6}), (|S|=k), and fixed values on the complementary coordinates. Orient each face by the increasing order of its free axes. The cubical boundary is
[
partial_k[S,b]=sum_{j=0}^{k-1}(-1)^j
igl([Ssetminus s_j,b_{s_j=1}]
      -[Ssetminus s_j,b_{s_j=0}]igr).
]
All incidence coefficients are integers.

## 2. Barycentric dual block

For a primal face (sigma), define its barycentric dual block (D(sigma)) as the union of barycentric simplices associated with chains
[
sigma=F_ksubset F_{k+1}subsetcdotssubset F_6=K.
]
It has dimension (6-k). Because (K) has boundary, the dual block is considered relative to the portion lying in (partial K). Thus the dual chain group in degree (6-k) has one generator for each primal (k)-face:
[
C^D_{6-k}(K,partial K)cong C^k(K).
]
With the dual orientation convention fixed by the ambient orientation (and degree-wise reorientation if needed), the dual incidence is the transpose of the primal coboundary:
[
oxed{partial^D_{6-k}=(partial_{k+1})^T.}
]
Consequently,
[
partial^D_{q-1}partial^D_q=0
]
is an exact integer identity, since it is the transpose of (partial_{k+1}partial_{k+2}=0). This is the relative dual chain complex, not a second copy of the absolute primal complex.

The resulting combinatorial duality is
[
H_q(K^*,partial K^*;mathbb Z)cong H^{6-q}(K;mathbb Z).
]
For the 6-ball, the only nonzero group is (H_6(K^*,partial K^*)congmathbb Z), dual to (H^0(K)congmathbb Z). The expected primal boundary ranks are ((63,129,111,49,11,1)), giving the dual relative ranks in reverse order. The audit checks the chain identities and the ranks against this exact cubical-ball certificate.

## 3. Gradient–barycenter susceptibility on each dual block

For every primal face (sigma=(S,b)), collect the barycenters (b_	au) of all cofaces (	ausupseteqsigma). There are exactly (2^{6-k}) such cofaces: each coordinate not free in (sigma) is either kept fixed or released as a free coordinate. The barycenter coordinates on (S) are always (1/2); on each complementary axis they are independently either the original fixed value (b_a) or (1/2).

With equal weights, the covariance of these coface barycenters is therefore exactly
[
oxed{Sigma_{D(sigma)}
=rac1{16}P_{S^perp},}
]
where (P_{S^perp}) is the coordinate projector onto the axes not free in (sigma). Hence
[
operatorname{rank}Sigma_{D(sigma)}=6-k.
]
This is precisely the tangent/normal rank expected for a ((6-k))-dimensional dual block. It is not a full-rank ambient metric when (k>0), and must not be inverted on all of (mathbb R^6).

For exponential landmark weights (p_	au(lambda)propto e^{lambda gcdot b_	au}), the exact response law remains
[
rac{dc_{D(sigma)}}{dlambda}
=Sigma_{D(sigma)}(lambda)g.
]
At (lambda=0), the isotropic normal response is (g/16) projected onto the dual-block normal space. Under a declared PSU linear metric map (A), the tensor transforms as (ASigma A^T). The isotropic Q6 construction does not manufacture PSU anisotropy; that remains an independent metric input from T209.

## 4. What is now established, and what remains

Established by this certificate:
- the complete cubical face-poset dual blocks of the Q6 6-ball;
- the relative dual chain groups and exact integer incidence-square-zero identities;
- the coface-barycenter count and exact rank-((6-k)) covariance on every dual block;
- the compatibility of the gradient–barycenter response with the tangent rank of each dual block.

Still open for the full T210 target:
- an explicit geometric orientation/triangulation export of every dual block and its boundary pieces;
- the metric inner products and primal/dual mass matrices;
- a metric-normalized primal/dual Hodge pair and its signed double-star identity;
- the specific PSU throat coupling and any (V_6\to H^2) map.

**Conclusion:** the gradient–barycenter law is now attached to the actual relative barycentric dual blocks, rather than only to isolated maximal simplices. The topological dual chain complex and the local geometric response are certified separately and can now be assembled without confusing susceptibility with the Hodge star.
