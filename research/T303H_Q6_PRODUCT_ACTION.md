# T303h — Explicit product action on the 64 states of Q6

## State space and action

Write
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3.
\]
The two channels are tagged by their coordinate positions. For
\(g_L,g_R\in GL(3,2)\), define
\[
\rho(g_L,g_R)(u,v)=(g_Lu,g_Rv).
\]
This is an action of the direct product
\[
GL(3,2)_L\times GL(3,2)_R,
\qquad |GL(3,2)|=168,
\]
of order \(168^2=28224\). The standard Fano incidence in each channel is
the projective plane on the seven nonzero vectors, with lines
\(\{u,v,u+v\}\). The audit checks all 168 matrices against all seven
incidence lines.

## Four exact orbits

The action preserves, and is transitive on, the four strata:
\[
\begin{aligned}
&\{(0,0)\} &&\text{size }1,\\
&\{(u,0):u\ne0\} &&\text{size }7,\\
&\{(0,v):v\ne0\} &&\text{size }7,\\
&\{(u,v):u\ne0,\ v\ne0\} &&\text{size }49.
\end{aligned}
\]
Hence the exact orbit decomposition is \(1+7_L+7_R+49\), covering all
64 states. The audit exhausts all 28,224 ordered product elements and checks
their action as bijections on all 64 states.

## Channel exchange

Define
\[
\tau(u,v)=(v,u).
\]
Then \(\tau^2=1\), and pointwise on all 64 states,
\[
\tau\rho(g_L,g_R)\tau^{-1}=\rho(g_R,g_L).
\]
Thus adjoining channel exchange gives the semidirect product
\[
\bigl(GL(3,2)_L\times GL(3,2)_R\bigr)\rtimes C_2
\]
of order \(2\cdot168^2=56448\). The exchange is not an element of the
factor-preserving product action; it is the outer symmetry swapping its two
factors.

## Relation to the two Jitterbug Fano copies

T303g established two separately tagged Fano incidence planes and the
independent product action on their disjoint incidence sum. T303h now places
the same abstract product action on the full 64-state Cartesian product
\(Q_6\), with the expected orbit decomposition and factor exchange.

This is an exact finite/combinatorial result. It does **not** show that every
pair \((g_L,g_R)\) is realized by a continuous deformation of the actual
Jitterbug panel-frame field. The geometric normal matching from T303g still
has diagonal stabilizer, and the complementary-frame half-turn remains a
separate exact geometric relation. A map identifying these geometric data
with the full 64-state action has not yet been constructed.

## Epistemic status

- **EXACT_FINITE_CERTIFICATE:** action of \(GL(3,2)_L\times GL(3,2)_R\) on all 64 states.
- **EXACT_ORBIT_CERTIFICATE:** orbit sizes \(1,7,7,49\), with transitivity checked in every stratum.
- **EXACT_FINITE_CERTIFICATE:** Fano incidence preservation in each channel.
- **EXACT_FINITE_CERTIFICATE:** channel-exchange conjugation and semidirect order 56,448.
- **OPEN:** realization of arbitrary independent product elements by the continuous Jitterbug frame field.
- **OPEN:** a geometric intertwiner connecting the full 64-state action to the panel-frame half-turn.
- **OPEN:** physical spinor interpretation.

## Reproduction

\`\`\`bash
python -m unittest tests.test_t303h_q6_product_action -v
python scripts/audit_t303h_q6_product_action.py
\`\`\`
