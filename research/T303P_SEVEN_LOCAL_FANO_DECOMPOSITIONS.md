# T303p — Seven local Fano decompositions and the two Q6 channels

## Goal

T303n/T303o show that the decomposition (1+2+3) is local to the
stabilizer (S_4) of one selected Fano line. T303p constructs the complete
family obtained by moving that line through the seven lines of
(PG(2,2)).

## The seven local decompositions

Write the centered real permutation module as
[
V_0=mathbf1^perpsubsetmathbb R^7,qquad dim V_0=6.
]
For each Fano line (L), choose (g_Lin GL(3,2)) carrying the reference
line (L_0={011,101,110}) to (L). Transport the T303m panel embedding
(A:mathbb R^3	o V_0) by
[
A_L=P(g_L)A,qquad
P_{m panel}(L)=rac1{16}A_LA_L^T.
]
The choice of representative does not affect the panel subspace or its
orthogonal projector because the reference (S_4) stabilizer preserves
the reference panel image.

Set (w_L=P(g_L)w), where (w) has value (4) on (L_0) and (-3)
off (L_0). Then (w_L) has value (4) on (L), (-3) off (L), and
(|w_L|^2=84). Define
[
P_1(L)=rac1{84}w_Lw_L^T,quad
P_{m res}(L)=I-rac17J-P_{m panel}(L),quad
P_2(L)=P_{m res}(L)-P_1(L).
]
The exact audit proves, for each of the seven lines,
[
oxed{V_0=V_{m panel}(L)_3oplusmathbb Rw_Loplus V_2(L)}
]
as an orthogonal decomposition with dimensions (3+1+2).

In fact (V_2(L)) is the zero-sum plane supported on the three points of
(L). Its projector has (2/3) on the three diagonal entries, (-1/3)
on the six off-diagonal entries within (L), and zero elsewhere.

## How the seven decompositions relate

The seven lines form one (GL(3,2))-orbit. Each line stabilizer has order
24 and is isomorphic to (S_4); hence (168/24=7) local decompositions.
The full group permutes the seven decompositions transitively rather than
preserving one of them.

For two distinct Fano lines (L
e M), their intersection is one point.
The corresponding two-planes have zero intersection, but are not
orthogonal. The exact projector calculation gives
[
operatorname{tr}(P_2(L)P_2(M))=rac49.
]
This is the same for all 21 unordered pairs of distinct lines.

## Two independent channels and Q6

Keep the two Fano copies separately tagged. The left channel chooses a line
(L), the right channel independently chooses a line (M). Thus the local
decomposition labels form
[
mathcal L	imesmathcal L,qquad |mathcal L	imesmathcal L|=7^2=49.
]
The group (GL(3,2)_L	imes GL(3,2)_R), of order (168^2=28224), acts
transitively on these 49 ordered pairs. The stabilizer of a selected pair
has order (24^2=576), so orbit-stabilizer gives (28224/576=49).

This is the exact finite representation-theoretic bridge to the two
independent Q6 factors: the local Fano frame choice in one channel is not
forced to match the choice in the other. The 49 labels are choices of local
incidence frames, not 49 additional Q6 states and not a new partition of
the 64 vertices. The existing (1+7+7+49) state-orbit decomposition of
Q6 remains a distinct statement.

## What is and is not established

- **EXACT_RATIONAL_PROJECTOR_CERTIFICATE:** seven orthogonal (3+1+2)
  decompositions of the centered Fano module.
- **EXACT_RATIONAL_CERTIFICATE:** distinct local two-planes have trivial
  intersection and projector overlap (4/9).
- **EXACT_FINITE_ORBIT_STABILIZER:** 49 independent ordered local-frame
  choices under the product group.
- **OPEN:** a continuous Jitterbug/Vesica realization of the seven choices,
  a map from these local decompositions to physical panel motion, and any
  spin/actuator interpretation.

The finite result does not by itself identify a particular local Fano line
with a geometric panel axis. Such an identification requires an explicit
equivariant geometric map.
