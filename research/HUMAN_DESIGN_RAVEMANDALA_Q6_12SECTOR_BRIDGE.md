# Human Design Rave Mandala, the 12-sector cycle, and Q6

**Status:** exact geometric/combinatorial audit under the stated angular convention. Interpretive and physical identifications remain open.

## Executive result

Four structures must be distinguished:

1. Human Design's Rave Mandala overlays 64 I Ching hexagram Gates on the 360-degree tropical zodiac, divided into 12 signs.
2. Aquarius describes 12 coupled vessels on a ring and uses a 12-position cyclic organization.
3. The Unifier, Theorem T14, proves the exact arithmetic identity
   \[
   x\equiv4(x\bmod3)-3(x\bmod4)\pmod{12},
   \]
   giving \(\mathbb Z/12\mathbb Z\simeq\mathbb Z/3\mathbb Z\times\mathbb Z/4\mathbb Z\).
4. Q6 has 64 vertices, naturally usable as labels for the 64 hexagrams after a line/bit convention is fixed.

These structures can be connected, but their identification is not automatic. The exact angular calculation below gives a useful negative result: none of the 12 zodiac boundaries coincides with a Gate boundary. A 30-degree zodiac rotation therefore does not permute the 64 Gate intervals. The two partitions have a common refinement of **76**, not 192, angular cells.

## 1. Rave Mandala convention

Use tropical ecliptic longitude \(\lambda\in[0,360^\circ)\), measured from 0° Aries in the increasing direction.

- Each zodiac sign is a half-open interval of width \(30^\circ\).
- Each Gate occupies \(360^\circ/64=5.625^\circ=5^\circ37'30''\).
- Each Line occupies \(5.625^\circ/6=0.9375^\circ=0^\circ56'15''\).
- Gate 41 begins at 2°00′ Aquarius, i.e. \(\lambda_0=302^\circ\).
- The fixed Gate sequence in increasing longitude, beginning at Gate 41, is:

\[
\begin{split}
(&41,19,13,49,30,55,37,63,22,36,25,17,\\
 &21,51,42,3,27,24,2,23,8,20,16,35,\\
 &45,12,15,52,39,53,62,56,31,33,7,4,\\
 &29,59,40,64,47,6,46,18,48,57,32,50,\\
 &28,44,1,43,14,34,9,5,26,11,10,58,\\
 &38,54,61,60).
\end{split}
\]

For zero-based position \(i\in\{0,\ldots,63\}\), Gate \(G_i\) occupies
\[
I_i=[302^\circ+5.625^\circ i,\;302^\circ+5.625^\circ(i+1))
\pmod{360^\circ}.
\]

## 2. Exact overlay with the twelve signs

Let sign \(S_k\) be
\[
S_k=[30^\circ k,\;30^\circ(k+1)),\quad k=0,\ldots,11,
\]
with Aries \(k=0\), Taurus \(k=1\), …, Pisces \(k=11\).

The table gives every Gate/sign intersection, using degrees measured from the beginning of that sign. Partial intervals indicate a Gate straddling a sign boundary.

| Sign | Gate intervals intersecting the sign (local degrees) |
|---|---|
| Aries | 25: 0–3.875; 17: 3.875–9.5; 21: 9.5–15.125; 51: 15.125–20.75; 42: 20.75–26.375; 3: 26.375–30 |
| Taurus | 3: 0–2; 27: 2–7.625; 24: 7.625–13.25; 2: 13.25–18.875; 23: 18.875–24.5; 8: 24.5–30 |
| Gemini | 8: 0–0.125; 20: 0.125–5.75; 16: 5.75–11.375; 35: 11.375–17; 45: 17–22.625; 12: 22.625–28.25; 15: 28.25–30 |
| Cancer | 15: 0–3.875; 52: 3.875–9.5; 39: 9.5–15.125; 53: 15.125–20.75; 62: 20.75–26.375; 56: 26.375–30 |
| Leo | 56: 0–2; 31: 2–7.625; 33: 7.625–13.25; 7: 13.25–18.875; 4: 18.875–24.5; 29: 24.5–30 |
| Virgo | 29: 0–0.125; 59: 0.125–5.75; 40: 5.75–11.375; 64: 11.375–17; 47: 17–22.625; 6: 22.625–28.25; 46: 28.25–30 |
| Libra | 46: 0–3.875; 18: 3.875–9.5; 48: 9.5–15.125; 57: 15.125–20.75; 32: 20.75–26.375; 50: 26.375–30 |
| Scorpio | 50: 0–2; 28: 2–7.625; 44: 7.625–13.25; 1: 13.25–18.875; 43: 18.875–24.5; 14: 24.5–30 |
| Sagittarius | 14: 0–0.125; 34: 0.125–5.75; 9: 5.75–11.375; 5: 11.375–17; 26: 17–22.625; 11: 22.625–28.25; 10: 28.25–30 |
| Capricorn | 10: 0–3.875; 58: 3.875–9.5; 38: 9.5–15.125; 54: 15.125–20.75; 61: 20.75–26.375; 60: 26.375–30 |
| Aquarius | 60: 0–2; 41: 2–7.625; 19: 7.625–13.25; 13: 13.25–18.875; 49: 18.875–24.5; 30: 24.5–30 |
| Pisces | 30: 0–0.125; 55: 0.125–5.75; 37: 5.75–11.375; 63: 11.375–17; 22: 17–22.625; 36: 22.625–28.25; 25: 28.25–30 |

Exactly 12 Gates straddle sign boundaries: 30, 25, 3, 8, 15, 56, 29, 46, 50, 14, 10, and 60. Each zodiac boundary lies strictly inside one Gate. There are no coincident boundaries. The union of the 64 Gate boundaries and 12 sign boundaries therefore has 76 distinct points and creates 76 positive-length angular cells.

The 64 Gate intervals and 12 sign intervals are overlapping partitions, not nested partitions and not a 192-cell common grid.

## 3. Why a 30-degree zodiac rotation does not act on the 64 Gates

A one-sign rotation is \(30^\circ\). In Gate-width units,
\[
\frac{30^\circ}{5.625^\circ}=\frac{16}{3},
\]
which is not an integer. A Gate boundary is therefore carried to the interior of a Gate, not to another Gate boundary.

Thus:
- the continuous circle has a natural \(C_{12}\) action by 30-degree rotations;
- the 64 Gate labels do not inherit that action by rigid rotation;
- a Gate-to-sign assignment based on midpoint or majority overlap is possible, but is a convention-dependent classification that discards exact overlap information;
- the exact construction is the 76-cell common refinement, with incidence maps to both the 12 signs and the 64 Gates.

A 12-fold permutation action on Gate labels would require a separately defined combinatorial rule. It must not be called the geometric zodiac rotation.

## 4. Exact 12-by-64 incidence matrix and the surviving C4 symmetry

Define the overlap matrix (M\in\mathbb Q^{12\times64}) by
[
M_{s,i}=\operatorname{length}(S_s\cap I_i).
]
Rows are the 12 zodiac signs in Aries-to-Pisces order. Columns are the 64 Gates in the Rave Mandala order listed above. The machine-readable matrix is stored in
`research/data/HUMAN_DESIGN_GATE_SIGN_INCIDENCE_EIGHTHS_DEG.csv`.
Its entries are integers in units of (1/8) degree, so the exact angle is (M_{s,i}/8) degrees. Every row sums to 240 units (30 degrees), every column to 45 units (5.625 degrees), and all entries are nonnegative integers.

There is an exact rotational symmetry that survives in the *joint incidence matrix*. A 90-degree rotation is three zodiac sectors and exactly sixteen Gate intervals:
[
M_{(s+3)\bmod12,,(i+16)\bmod64}=M_{s,i}.
]
Thus the coupled sign/Gate incidence structure has a (C_4) action. The first nonzero zodiac rotation preserving the Gate partition is 90 degrees; 30 and 60 degrees do not preserve it. Testing all twelve reflections of the zodiac dihedral group (D_{12}) gives no reflection that preserves the Gate boundary set. Therefore the intersection of the zodiac (D_{12}) transformations with the symmetries of the Gate partition is exactly the rotational subgroup (C_4). This is an exact equivariance statement with a specified action on rows and columns.

However, this (C_4) action does **not** extend to an automorphism of the Q6 graph under the King Wen binary encoding specified below. Under the induced Gate permutation (G_i\mapsto G_{i+16}\), only 128 of the 192 Q6 edges map to Q6 edges; the other 64 map to pairs at Hamming distance 5. The C4 symmetry belongs to the angular incidence data, not to Q6 adjacency.

This distinction is central: the Human Design wheel supplies a cyclic/geometric action, while Q6 supplies a Hamming graph. They share the 64-element label set, but the angular symmetry is not a cubical symmetry.

## 4. The independent arithmetic twelve in The Unifier and Aquarius

The Unifier's Theorem T14 states
\[
x\equiv4(x\bmod3)-3(x\bmod4)\pmod{12}.
\]
The right-hand side has the same residues as \(x\) modulo 3 and modulo 4:
\[
4\equiv1\pmod3,\quad4\equiv0\pmod4,\quad
-3\equiv0\pmod3,\quad-3\equiv1\pmod4.
\]
Since 3 and 4 are coprime, the Chinese remainder theorem gives a unique residue modulo 12. Hence
\[
\mathbb Z/12\mathbb Z\simeq\mathbb Z/3\mathbb Z\times\mathbb Z/4\mathbb Z.
\]

This is an exact algebraic isomorphism. It is not, without an additional map, a derivation of the twelve zodiac signs or of the Rave Mandala Gate placement. It can provide coordinates for a 12-cycle: one ternary coordinate and one four-state coordinate.

Aquarius independently describes twelve coupled vessels on a ring. To identify that ring with the Human Design zodiac wheel, the model must specify:
1. the zero point and orientation of the ring;
2. whether a site denotes a sign, residue class, vessel, or another state;
3. the map from the 12 sites to the 12 sign intervals;
4. the map from each site to Gate/sign overlap cells;
5. the operation represented by advancing one site.

Until then, the common 12 is an exact CRT factorization plus a structural analogy, not a proved identification.

## 5. The 64 Gates and Q6

The six-cube is
\[
Q_6=(\{0,1\}^6,E),\qquad (u,v)\in E\iff d_H(u,v)=1.
\]
It has 64 vertices, 192 edges, and 240 square faces.

An I Ching hexagram has six binary lines once a convention is fixed for:
- which line is coordinate 1 (bottom-to-top or top-to-bottom);
- which bit denotes a solid line and which denotes a broken line;
- whether the first line is the most- or least-significant bit.

This gives a bijection between the 64 hexagrams and the 64 vertices of Q6. It is an exact set-theoretic encoding, but it does not make the Human Design circular order identical to Q6 adjacency.

Once the convention is fixed, the Rave Mandala sequence induces a cyclic ordering of the 64 Q6 vertices. It is a Hamiltonian cycle only if every consecutive pair, including the last and first, has Hamming distance exactly one. This must be tested. Even if it is Hamiltonian, the remaining 128 Q6 edges are extra adjacency relations not specified by the circular order.

Using the received King Wen numbering and the six-bit convention **bottom line first, yang = 1, yin = 0**, the fixed Gate sequence can be tested directly against Q6 adjacency. The Hamming-distance distribution between successive Gates (including the wrap from Gate 60 back to Gate 41) is:

| Hamming distance | Number of successive pairs |
|---:|---:|
| 1 | 34 |
| 2 | 16 |
| 3 | 8 |
| 4 | 4 |
| 5 | 2 |
| **Total** | **64** |

Only 34 of the 64 consecutive Gate transitions are Q6 edges. Therefore the Rave Mandala circular ordering is a cyclic ordering of all 64 Q6 vertices, but **not a Hamiltonian cycle in Q6** under this standard line encoding. This conclusion is encoding-convention dependent only up to bit-coordinate permutations/complement conventions that preserve Hamming distance; reversing line order or swapping yin/yang globally does not change the distribution.

The 76-cell common refinement is a second object:
- each cell maps to one Gate and one zodiac sign;
- each cell inherits a Gate vertex label in Q6;
- its circular successor relation is a 76-cell cycle;
- the map to Q6 is many-to-one because some Gates are split by sign boundaries.

This incidence object is not Q6 itself.

## 6. Required deterministic tests

1. Verify 64 Gate intervals of width \(45/8^\circ\), total measure \(360^\circ\), with no gaps or overlaps.
2. Verify the Gate sequence is a permutation of 1 through 64.
3. Verify 12 sign intervals of width \(30^\circ\).
4. Verify no Gate boundary equals a sign boundary under the \(302^\circ\) phase.
5. Verify 76 distinct boundary points and 76 positive-length cells.
6. Verify each cell has exactly one Gate label and one sign label; all overlap lengths sum to \(360^\circ\).
7. Verify the chosen hexagram-to-bit map is bijective.
8. Compute Hamming distances between successive Gate words, including last-to-first; report the distribution without assuming a Hamiltonian cycle.
9. Verify T14 for all 12 residue classes and verify the CRT map is bijective.
10. Verify/document that a 30-degree rotation does not preserve the Gate partition.

## 7. Scientific and epistemic boundary

Human Design is used here as the historical/design source of the 64-Gate arrangement and the overlaid twelve-sign wheel. This audit treats that arrangement as a defined angular and combinatorial input. It does not endorse claims about personality, neutrinos, genetics, or physical causation.

Neither the Rave Mandala nor the CRT identity establishes a physical mechanism in Aquarius, Q6, electromagnetism, or Cartan geometry. The bridge becomes mathematical only after the maps and actions above are explicitly defined and the tests pass.

## References

- Human Design Collective, *Rave ABCs*, slides on the Rave Mandala and the 64 Gate wheel: https://courses.humandesigncollective.com/wp-content/uploads/2024/09/HDC-Rave-ABCs-Video-Slides.pdf
- *The Rave Mandala in Human Design Explained*: https://humandesign.so/foundations/the-rave-mandala
- *How an angle becomes a gate*: https://www.herzwandler.net/en/human-design/the-64-gates/
- Repository source paper (3).tex, The Unifier, Theorem T14 and the twelve-fold CRT/zodiac example.
- Repository source paper.tex, Aquarius v1.8.0, abstract and twelve-vessel ring.
- YiAtlas, *64 I Ching Hexagrams: King Wen Sequence and Line Patterns*, bottom-to-top line encoding: https://yiatlas.com/en/hexagrams
- The Human Design System, *The Rave Mandala*, Gate 41 anchor and Gate order: https://thehumandesignsystem.com/astrology/rave-mandala
