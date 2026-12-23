# T304 — Complementary-frame half-turn and the gauge stabilizer

## Objective

Continue T303h by identifying exactly what the already-certified complementary
Jitterbug frame relation permits, and what it does not permit. The goal is not
to announce a full geometric intertwiner prematurely.

## Exact geometric input

T303g records the ordered-frame identity
[
R_{-epsilon}=R_epsilon H,qquad
H=\operatorname{diag}(-1,-1,1).
]
The matrix satisfies (H^2=I), (det H=1), and
(operatorname{tr}H=-1). It is therefore a proper half-turn: the common
normal axis is fixed while both ordered in-plane axes reverse. This is
stronger than equality of unoriented panel normals, but it is still one
specific relative frame transformation.

## Exact finite compatibility result

Let the two Fano copies carry the natural (GL(3,2)) actions. A fixed
pointwise correspondence between their seven nonzero points is represented
in a chosen common chart by the diagonal matching
[
Delta={(x,x):xin\mathbb F_2^3, x\ne0}.
]
An element ((g_L,g_R)) preserves this matching pointwise iff
(g_Lx=g_Rx) for every nonzero (x). Since the nonzero vectors span
(\mathbb F_2^3), this is equivalent to (g_L=g_R). Thus the stabilizer
inside (GL(3,2)_L\times GL(3,2)_R) is exactly the diagonal subgroup,
of order 168, rather than the full product of order 28,224.

This is a necessary-condition statement about the **fixed shared matching**.
It is not a no-go theorem for every possible enriched geometric construction:
one may still add independent frame gauges, a moving correspondence, or
additional geometric data.

## Why this is the next useful step

T303h proves that the abstract product acts on all 64 pairs. T303g proves
that complementary panel frames differ by the exact half-turn (H).
T304 connects these results at the level of compatibility: a single fixed
cross-channel identification collapses the independent product to its
diagonal stabilizer. To recover the full product geometrically, a construction
must retain two independent channel frames/gauges rather than quotienting
them by one shared normal correspondence.

The channel exchange remains a separate involution:
[
\tau(g_L,g_R)\tau^{-1}=(g_R,g_L).
]
It exchanges the two channel labels; it does not turn a factor-preserving
transformation into a within-channel operation.

## Epistemic status

- **EXACT_CERTIFICATE:** (H^2=I), (det H=1), and (operatorname{tr}H=-1).
- **EXACT_FINITE_CERTIFICATE:** stabilizer of the fixed pointwise Fano matching is diagonal (GL(3,2)), order 168.
- **INHERITED_EXACT_CERTIFICATE:** independent product action on (Q_6), order 28,224, from T303h.
- **OPEN:** a geometric construction carrying arbitrary independent channel elements on the actual continuous Jitterbug panel-frame field.
- **OPEN:** a full geometric intertwiner between the 64-state product action and moving panel frames.
- **OPEN:** physical spinor/actuator interpretation.

## Reproduction

```bash
python scripts/audit_t304_jitterbug_frame_gauge_intertwiner.py
python -m unittest tests.test_t304_jitterbug_frame_gauge_intertwiner -v
```
