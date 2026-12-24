# Q6 — low-rank flat permutation characters

## Purpose

The complete orbit decompositions in ranks one, two and three give finite
permutation representations of
\[
G=\operatorname{Aut}(Q_6)=C_2^6\rtimes S_6,
\qquad |G|=46,080.
\]
The next representation-theoretic datum is the character
\[
\chi_r(g)=|\{F\in\mathcal F_r:gF=F\}|,
\]
where \(\mathcal F_r\) is the set of rank-\(r\) flats of the graphic
matroid of the cube graph.

## Certificate

The script `scripts/q6_low_rank_flat_character.py` constructs the complete
flat universes for ranks 1, 2 and 3, then counts fixed flats under:
- one coordinate flip (a representative of the coordinate-flip conjugacy class);
- one coordinate transposition (a representative of the pure coordinate-
  permutation transposition class).

The action is exact on vertex masks. Rank-three masks use the same four
16-bit lookup tables as the complete orbit enumerator. The output JSON
contains the fixed-flat counts and universe sizes; it is reproducible with:

```bash
python scripts/q6_low_rank_flat_character.py
```

## Mathematical interpretation and limits

For each sampled element, the reported number is exactly the trace of its
permutation matrix on \(\mathbb Q^{\mathcal F_r}\). It is therefore a
character value, not merely an orbit-size statistic.

This is deliberately a partial character certificate. It does **not**
determine the full character table of \(G\), does not decompose these
modules into irreducibles, and does not give the character of
\(A^1\): the latter starts from the permutation module on *all* nonempty
proper flats, not only ranks 1–3, and then quotients by the 191-dimensional
augmentation relation module. In particular, subtracting the relation
character from the rank-one-flat character would be mathematically wrong.

No Lefschetz multiplication matrix or Hodge–Riemann signature is asserted.
Those remain separate exact tasks.
