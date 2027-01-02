# GEOM-NARESSI-40 — B7 fixed-star path-groupoid holonomy

## Question

At the half-turn-fixed equatorial vertex v3, the two dual-star paths from L3 to the canonical reference face U2 are
[
P_1=(L_3,L_2,U_2),qquad P_2=(L_3,U_3,U_2).
]
The reflection-reversal involution exchanges these paths. GEOM-NARESSI-38 proves a combinatorial midpoint obstruction to any reflection-invariant finite walk in this four-face star. The present dossier asks whether the BGTD connection distinguishes the two paths and, if so, records the comparison as a groupoid transition rather than choosing a preferred path.

## Transport convention

The BGTD edge angle alpha maps right-face coordinates to left-face coordinates. For the edge ordering e_0..e_6, a_0..a_6, b_0..b_6, the two path transports are
[
T(P_1)=R(\alpha_{b_3})R(\alpha_{e_2})
      =R(\alpha_{b_3}+\alpha_{e_2}),
]
[
T(P_2)=R(-\alpha_{a_3})R(\alpha_{e_3})
      =R(\alpha_{e_3}-\alpha_{a_3}).
]
Their relative transport is
[
H_{v_3}=T(P_2)^{-1}T(P_1).
]
This is the holonomy of the dual four-cycle, with orientation fixed by the displayed path comparison.

## Numerical result

The audit imports the canonical BGTD Levi-Civita angles from the existing connection generator and computes both 2x2 transport matrices. In the current numerical reconstruction:
[
\alpha_{e_2}\simeq-\pi,quad
\alpha_{e_3}\simeq+\pi,quad
\alpha_{a_3}\simeq\alpha_{b_3}\simeq-0.75047742948665.
]
Thus the unwrapped path angles are approximately
[
\theta(P_1)\simeq-3.89207008307644,qquad
\theta(P_2)\simeq+3.89207008307644.
]
The wrapped relative angle is approximately (-1.50095485897330) radians. The two transports are therefore not equal. The committed audit and CI output are authoritative for the exact run; values above are floating-point diagnostics.

## Interpretation and limits

- **NUMERIC:** the BGTD path transports differ, and their relative matrix is a nontrivial SO(2) transition around the dual star cycle.
- **PROVED (combinatorial, from GEOM-NARESSI-38):** no reflection-invariant finite walk exists in this four-face star under the given face involution.
- **OPEN:** whether the path-groupoid representation descends to a well-defined stalk map compatible with D0, D1 and the full Cartan operator; whether a different bundle object is required; any Majorana identification.
- This does not alter the separate C60 Stone–Wales analysis and does not identify a Stone–Wales move with a B7 move.

The appropriate next step is to formulate the vertex fibre as a path-groupoid module with the above cycle holonomy as its transition, then test naturality against each incident edge restriction. No arbitrary O(2) fitting is permitted.
