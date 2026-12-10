# Q6 genus-129 métro: explicit H0 inclusion matrices

**Status:** H0 inclusion gate EXACT_CERTIFICATE for the cubical block/handle model; full métro OPEN.

The cubical handlebody model has 64 vertex 3-balls and 192 product 1-handles, with incidence graph Q6. For a Gray prefix W, cut each crossing handle at its midpoint. The selected piece retracts onto Q6[W], and the complementary piece retracts onto Q6[V\W]. The ambient double is connected.

The exact finite audit checks all 63 proper nonempty prefixes and all 63 complements. Each induced graph is connected. Thus all four spaces in the two inclusion maps have H0 equal to Q, and each map is represented in component bases by
\[
[1]:\mathbb Q\longrightarrow\mathbb Q,
\]
so both maps have rank one and are injective. This is precisely the (5′)–(6′) homology gate for the dimension-three target (d=4,k=2), where k−2=0.

A dedicated regression test now checks the 126 inclusions:
`tests/test_q6_m3_metro_h0_inclusions.py`.

**Scope restriction:** this is the H0 gate for the explicit cubical block/handle model. It does not certify the separate star-adapted triangulation, the full Conditions (1)–(3), hereditary link compatibility, the Artinian/socle quotient, or any Lefschetz determinant. Therefore it is not a proof of the complete Adiprasito métro or Theorem 9.2.
