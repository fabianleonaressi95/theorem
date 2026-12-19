# Exact parity obstruction: soccer-ball graph to Q6

## Result

There is no edge-preserving graph homomorphism from the truncated-icosahedron
1-skeleton to the Q6 hypercube graph.

This is an exact combinatorial obstruction, not a numerical observation.

## Proof

The truncated icosahedron has 12 pentagonal faces. Each pentagon boundary is
a closed walk of length five in its 1-skeleton.

The Q6 graph has vertices (q\in\{0,1\}^6), with an edge between two
vertices when they differ in exactly one coordinate. Color each Q6 vertex by
the parity of its Hamming weight:
[
c(q)=q_1+\cdots+q_6\pmod 2.
]
Every Q6 edge changes this parity, so Q6 is bipartite. A bipartite graph has
no odd closed walks.

If an edge-preserving graph homomorphism mapped the soccer-ball graph to Q6,
the five successive edges of each pentagon would map to five Q6 edges and
form a closed walk of length five. This is impossible. Hence no such map
exists.

## Consequence for the previous graph-map audit

The earlier PR #1468 routes each soccer-ball edge along a multi-edge shortest
path in Q6. That construction is consistent with this theorem because it
does not preserve each source edge as one target edge. It is a path map, not
an edge-preserving graph homomorphism.

## Minimal parity repair

Subdividing every source edge once doubles every face boundary length:
pentagons become 10-cycles and hexagons become 12-cycles. Thus the parity
obstruction disappears. This is only a necessary repair of the odd-cycle
obstruction; it does not prove an embedding, a cellular map, or metric and
connection compatibility.

## Epistemic status

- Nonexistence of an edge-preserving graph homomorphism into Q6: EXACT_CERTIFICATE.
- Uniform one-subdivision removes the parity obstruction: EXACT_CERTIFICATE.
- Existence of a cellular embedding after subdivision: OPEN.
- Pullback of the soccer-ball Regge connection and comparison with Q6
  Weitzenboeck curvature: OPEN.

## Reproduction

Run: `python -m pytest -q tests/test_soccerball_q6_parity_obstruction.py`
