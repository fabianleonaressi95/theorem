# T303q — Fano local transport cocycle and two-channel exchange

## Setup

Let \\(\\mathcal L\\) be the seven lines of \\(PG(2,2)\\), and fix
the reference line \\(L_0=\\{011,101,110\\}\\). For every line (L),
choose one deterministic representative (g_L\\in GL(3,2)) with
(g_L L_0=L). The choice is a gauge: another representative is
(g_Ls_L), where (s_L\\in\\operatorname{Stab}(L_0)\\cong S_4).

## Transport

For an ordered pair of lines define
[
T_{M\\leftarrow L}=g_Mg_L^{-1}\\in GL(3,2).
]
Then (T_{M\\leftarrow L}(L)=M), and for every ordered triple
[
oxed{T_{N\\leftarrow M}T_{M\\leftarrow L}
=T_{N\\leftarrow L}.}
]
This is a strict finite-group cocycle for the chosen representatives.
The associated seven local projectors (panel 3-space, fixed line, residual
2-plane) obey exact equivariance:
[
P(T_{M\\leftarrow L})P_a(L)P(T_{M\\leftarrow L})^T=P_a(M).
]

## Gauge qualification

If representatives change by (g_L\\mapsto g_Ls_L), then
[
T_{M\\leftarrow L}mapsto
g_Ms_Ms_L^{-1}g_L^{-1}.
]
Thus the group-valued transition matrix depends on the chosen local gauges.
The three orthogonal projectors do not: the line stabilizer preserves each
summand. The intrinsic object is therefore the family of local subspaces
and its gauge-covariant transport, not a preferred matrix-valued connection
without a frame convention.

## Two independent channels

For the two separately tagged Fano factors use
[
T^{(2)}_{(M_L,M_R)\\leftarrow(L_L,L_R)}
=
(T_{M_L\\leftarrow L_L},T_{M_R}\\leftarrow L_R).
]
The 49 ordered pairs of local lines form one orbit under
(GL(3,2)_L\\times GL(3,2)_R). Composition is componentwise and exact.
Channel exchange sends ((L_L,L_R)) to ((L_R,L_L)) and swaps the two
transport components. It conjugates the product action; it does not identify
the two channels.

## Audit

The standard-library audit checks:
- all 49 single-channel transitions;
- equivariance of all three projectors for every transition;
- all 343 ordered single-channel triples;
- inverses and identity transitions;
- all 2,401 ordered transitions between the 49 two-channel labels;
- all 117,649 ordered two-channel triples;
- compatibility with channel exchange;
- order 24 of every line stabilizer.

All calculations use exact integer matrices over the permutation action on
the seven Fano points. The denominators of the orthogonal projectors are
constant (16, 84, and 3), so conjugation is checked on their integer
numerators.

## Epistemic status

- **EXACT_FINITE_GROUP_CERTIFICATE:** transport and strict cocycle.
- **EXACT_INTEGER_MATRIX_CERTIFICATE:** equivariance of the three local
  summands.
- **EXACT_PRODUCT_ACTION:** independent two-channel transport and exchange.
- **OPEN:** continuous realization by Jitterbug/Vesica panel motion;
  any physical spin or holonomy interpretation. The finite cocycle alone
  is not a continuous geometric holonomy.
