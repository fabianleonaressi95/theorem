# GEOM-BB-30 — Integral exchange-equivariant B7 → Q6 chain map

**Parent:** GEOM-BB-29 / PR #2034.  
**Branch:** `research/t381-integral-b7-q6-chain-map-v01`.

## 1. Correction of the factor-two no-go

The previous no-go imposed the unnecessary restriction that each exchanged B7 cap map separately into the one-dimensional anti-invariant line (mathbb Q z). Under that restriction, equivariance forces the two images to be equal, and the fundamental image has an even coefficient.

The target Q6 chain complex has a larger integral chain group. We can use the two separate cube-boundary cycles before taking their anti-invariant difference.

Let
[
c_L=partial[0;0,1,2],qquad
c_R=partial[0;3,4,5]=S(c_L),
]
and
[
z=c_L-c_R.
]
Both (c_L,c_R) are integral 2-cycles with disjoint supports, and (S z=-z).

## 2. Integral chain map

On the B7 oriented face basis (U_i,L_i), define
[
F_0(v)=0_{Q6},qquad F_1=0,
]
and in degree two
[
oxed{F_2(U_0)=c_L,quad F_2(L_0)=-c_R,quad
F_2(U_i)=F_2(L_i)=0 (i=1,ldots,6).}
]

Because (c_L,c_R) are cycles, (partial_2F_2=0=F_1partial_2). The degree-one chain identity is immediate since (F_1=0) and (F_0partial_1=0). Thus (F) is an integral chain map.

Pole exchange has (J(U_0)=-L_0), (J(L_0)=-U_0), while (S(c_L)=c_R), (S(c_R)=c_L). Hence
[
SF_2(U_0)=c_R=F_2(JU_0),
]
and similarly on (L_0); all remaining generators map to zero. The map is exchange-equivariant.

For the fundamental cycle
[
Gamma_{B7}=sum_{i=0}^6(U_i+L_i)
]
we obtain
[
oxed{F_2(Gamma_{B7})=c_L-c_R=z.}
]
The image is the primitive integral anti-invariant cycle, not twice that cycle.

## 3. Weighted sheaf-chain compatibility

Let (T_k=A_k^{-1}) be the diagonal gauge maps from the B7 weighted sheaf-chain complex to the ordinary cellular chain complex, as in T386.7. Define
[
F_k^{m wt}=F_kT_k.
]
The existing exact gauge identities imply
[
partial_k^{Q6}F_k^{m wt}
=F_{k-1}^{m wt}D_{k-1}^{T}.
]
The diagonal weights commute with pole exchange, so weighted equivariance is retained. The weighted fundamental cycle maps to (z).

## 4. Reduction modulo two

All matrices of (F) have integer entries. Therefore tensoring with (mathbb F_2) is legitimate and preserves the chain-map and equivariance identities:
[
F_{mathbb F_2}=F_{mathbb Z}otimesmathbb F_2.
]
Since minus equals plus over (mathbb F_2),
[
F_{mathbb F_2}(arGamma_{B7})
=ar c_L+ar c_R
=ar z
e0.
]
The supports of (c_L,c_R) are disjoint, each containing six squares, so the mod-2 image is nonzero.

## 5. Exact status and limits

- **EXACT_CERTIFICATE:** integral chain-map identities.
- **EXACT_CERTIFICATE:** pole/block exchange equivariance.
- **EXACT_CERTIFICATE:** weighted sheaf-chain compatibility via the T386.7 diagonal gauge.
- **EXACT_CERTIFICATE:** nonzero induced mod-2 chain map on the fundamental class.
- **OPEN:** geometric locality or a simplicial realization respecting the B7/Fano incidence pointwise.
- **OPEN:** Hodge-Laplacian intertwining.
- **OPEN:** intertwining the B7 Cartan torsion operator with the Q6 Q8 obstruction cochain.

The earlier factor-two obstruction is not a general obstruction to an integral map. It only rules out the special ansatz in which each cap image is already constrained to lie in the anti-invariant line (mathbb Qz).
