# Q6 hexagrams with Kun (Earth) as the null root

**Date:** 2026-12-04  
**Status:** exact finite combinatorial audit; geometric realization and Haramein 64-TG identification remain separate open tasks.

## Convention fixed

Use the six-bit encoding with Yin = 0 and Yang = 1, reading the lines from bottom to top. Then the Earth hexagram, **Kun**, is

\[
\mathrm{Kun}=000000=0.
\]

This is the zero vector in \\(\\mathbb F_2^6\\). It is the null root/reference state. It is not a nonzero direction and must not be assigned a nonzero displacement merely to make the count come out to 64.

There are still 64 hexagram labels in total: the null root plus 63 nonzero states. This is the correct rooted decomposition:

\[
\mathbb F_2^6=\{000000\}\sqcup
(\mathbb F_2^6\setminus\{000000\}),\qquad 64=1+63.
\]

The value zero is not the absence of the Earth hexagram; it is its exact algebraic value.

## Exact Q6 incidence audit

For the ordinary Hamming graph on all 64 bitstrings:
- vertices: 64;
- degree: 6 at every vertex;
- edges: 64·6/2 = 192.

Removing the null root and its six incident edges leaves:
- nonzero vertices: 63;
- induced edges: 192 − 6 = 186.

The number of square 2-faces of the six-cube is instead

\[
\binom{6}{2}2^{6-2}=15\cdot16=240.
\]

Therefore the reported number 240 has a precise Q6 combinatorial counterpart as the number of square 2-faces, **not** as the number of ordinary Q6 edges. This numerical equality is a candidate structural clue only; it does not prove that the 240 segments reported for the 64-TG are Q6 squares or that a square face is a segment.

## What this fixes for the 64-tetrahedron construction

1. Keep all 64 hexagrams as labels/states.
2. Pin Kun/000000 to the zero root.
3. Treat the other 63 hexagrams as non-null labels relative to that root.
4. Do not equate the 240 reported 64-TG segments with Q6 edges: Q6 gives 192 edges (186 on the nonzero induced subgraph).
5. Preserve 240 Q6 square faces as a distinct incidence layer that may be investigated as a bridge to the reported 240 segments, but only after an explicit map is constructed.
6. Keep the 64 tetrahedron cells, 63 non-null labels, 240 source-reported segments, and Q6's 240 square faces as different object types until a coordinate/incidence map proves their identification.

## Epistemic status

- **Exact:** binary encoding, Kun = zero, 64 = 1 + 63, Q6 edge count 192, rooted induced edge count 186, Q6 square-face count 240.
- **Not established:** a bijection from the 240 Q6 square faces to the 240 reported 64-TG segments; coordinates for the 63 source nodes; the 64 regular tetrahedron vertex lists; equivalence of the 40+24 and eight-star descriptions.
- **Not claimed:** this finite-state audit alone reconstructs the Haramein 64-TG.

## Reproducibility

Run the script and focused unittest:
- python scripts/audit_q6_kun_null_root.py
- python -m unittest tests.test_q6_kun_null_root -v
