# Vesica six-state sector and the eight Jitterbug panels: exact graph-level bridge

**Date:** 3 December 2026  
**Status:** exact finite graph correspondence; geometric and kinematic lifts remain open.

## Observation

The standard Jitterbug panel audit labels its eight rigid triangular panels by sign triples in {+1,-1}^3. Their panel-contact graph is Q3: two labels are adjacent when they differ in exactly one sign.

The T142 Vesica sector is the six-point regular hexagon {1, omega, omega^2, -1, -omega, -omega^2}, where omega = exp(2 pi i / 3). Its cyclic order is:

1, -omega^2, omega, -1, omega^2, -omega.

The antipodal involution sends position j to position j+3 modulo 6.

## Exact correspondence

There is no bijection between six states and eight panels. Instead, omit one antipodal pair of cube vertices. For the canonical choice (+,+,+) and (-,-,-), the six remaining labels in cyclic order are:

1. (+,+,-)
2. (+,-,-)
3. (+,-,+)
4. (-,-,+)
5. (-,+,+)
6. (-,+,-)

Every consecutive pair, including the last and first, differs in exactly one sign. No other edges occur among these six vertices. Their induced subgraph is therefore exactly C6.

The correspondence is:

| Vesica state | Jitterbug panel |
|---|---|
| 1 | (+,+,-) |
| -omega^2 | (+,-,-) |
| omega | (+,-,+) |
| -1 | (-,-,+) |
| omega^2 | (-,+,+) |
| -omega | (-,+,-) |

It is a graph isomorphism from the hexagon cycle to the induced six-panel cycle and it intertwines antipodal involutions: z -> -z corresponds to epsilon -> -epsilon. The two omitted panels are themselves antipodal. They are not redundant or disconnected: each has three shared-vertex contacts, giving six additional contacts from the omitted pair to the selected six-cycle. The selected C6 therefore accounts for six of the mechanism's 12 panel-contact joints; the other six contacts still involve the omitted panels.

The accompanying audit imports the actual panel-incidence map, reconstructs the shared-vertex contact graph and verifies that it equals Q3; it then computes the induced adjacency, verifies the six-cycle and checks antipodal compatibility. Deleting any of the four antipodal pairs of Q3 leaves an induced six-cycle. The chosen omitted pair is thus a coordinate convention, not a uniquely selected physical pair.

## Relation to the existing T143 RGS embedding: a non-composition result

T143 embeds the six Vesica basis states at Q6 integer labels (3, 5, 9, 4, 2, 14), with its archive-documented AntiTwin involution p(g) = g xor 7. PR #422 defines the panel quotient by the first three bits of a six-bit word. With the standard six-bit integer encoding, that projection is g >> 3. The six T143 labels therefore project to (000, 000, 001, 000, 000, 001): only **two** distinct panel labels, not the six vertices of the C6 above.

This is not a contradiction in either component result. It means the T143 embedding and the new panel-cycle map are different constructions and cannot be silently composed. Under the PR #422 split, xor 7 flips the last three fibre bits and leaves the panel label fixed; the combinatorial Q6 antipode xor 63 flips both blocks and therefore flips the panel label. The RGS AntiTwin p(g) = g xor 7 and the Q6 complement J(x) = x xor 63 are distinct involutions. The new audit records this explicitly.

A future bridge must decide whether to construct a new six-state Q6 lift that projects to the C6 panel subset, whether to alter/derive the quotient split, or whether the RGS AntiTwin is intentionally a fibre involution distinct from panel antipodality. No identification of these involutions is assumed.

## Q6 section-lift obstruction

Write Q6 = Q3_panel x Q3_fibre using the PR #422 first-three-bit quotient. Suppose a map s from the selected C6 into Q6 is a section of the panel quotient and sends every C6 edge to a single Q6 edge. Along each C6 edge, the panel coordinate already changes by one bit. For the lifted Q6 edge to have Hamming length one, its fibre coordinate must therefore stay unchanged. Since C6 is connected, the fibre coordinate is constant on all six states.

Consequently this edge-preserving section intertwines the C6 antipode with the **base-only** antipode (flip the first three bits, integer XOR 56), not with the full Q6 complement (flip all six bits, XOR 63). The full complement also flips the constant fibre coordinate, so it cannot agree with the section at the antipodal state. The audit exhibits a constant-fibre section and verifies these identities. This proves a no-go for an edge-preserving, quotient-section lift that is equivariant under XOR 63; it does not rule out a lift that maps edges to longer paths, uses multiple fibre states, or changes the quotient.

## What this establishes and what remains open

Established exactly: a six-state-to-six-panel-subset combinatorial correspondence compatible with antipodality. It is not a six-to-eight bijection.

Not established:
- the two omitted panels are physically absent, suppressed or dynamically redundant; they retain six shared-vertex contacts with the selected six panels;
- the six 3D panel frames reproduce the planar Vesica geometry;
- the map is selected by the Möbius boundary phase g(t), T101 trigram phases or Gray kinematic parameter;
- compatibility with the existing T143 Q6 embedding: its xor-7 AntiTwin projects to only two panel labels under the PR #422 quotient and is fibrewise, unlike panel antipodality;
- an edge-preserving Q6 section over the C6 cannot intertwine the panel antipode with the full xor-63 Q6 complement; the exact obstruction is the forced constancy of fibre bits;
- oriented shared-joint/frame transport compatibility along the full Gray branch;
- a geometric immersion of Q6/64-TG;
- a map to In2Infinity's five-solid Extended Jitterbug.

The four equivalent antipodal-pair choices expose a residual Q3 symmetry choice. A physical or phase-based principle must select one, or show the result is gauge-equivalent and independent of that choice.

## Next mathematical gate

Use this discrete map as a seed and compare it with the SO(3) panel frames in audits/jitterbug_panel_frames.py:
1. pull back the eight panel frames to the six selected labels;
2. compute the six shared-vertex contact transports around the induced cycle;
3. compare their ordered product (cycle holonomy) with the planar six-state antipodal transport;
4. test whether the two omitted panel frames follow from a symmetry/closure condition;
5. reconcile the new panel-level C6 map with T143's six-state Q6 embedding and the distinct xor-7 versus xor-63 involutions;
6. decide whether a non-edge-preserving or multi-fibre Q6 lift is mathematically required;
7. only then test dependence on the Vesica coordinate and Gray pseudo-arclength.

The frame/holonomy test is a new task, not part of the exact graph result. Nontrivial cycle holonomy is not automatically a defect; interpretation depends on the frame convention and chosen connection.

## Reproduction

    python scripts/audit_vesica_c6_jitterbug_panel_cycle.py
    python -m unittest tests.test_vesica_c6_jitterbug_panel_cycle -v

**Epistemic classification:** exact combinatorial isomorphism; candidate geometric/kinematic correspondence; global phase selection and frame transport open.
