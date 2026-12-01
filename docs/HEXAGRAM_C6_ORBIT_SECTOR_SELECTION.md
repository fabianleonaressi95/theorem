# Selecting the nine regular C6 copies in the 64 hexagrams

## Starting point and operator

The 64 states are ordered pairs of three-line trigrams \((a,b)\), with \(a\) the lower trigram and \(b\) the upper trigram. K'un is the reference trigram, so the state set has the partition \(1+7+7+49\) into reference, lower-only, upper-only, and mixed sectors.

The operator audited here is the cyclic shift of the six line positions, with positions ordered bottom-to-top within the lower trigram and then bottom-to-top within the upper trigram:
\[
ROT:(x_0,x_1,x_2,x_3,x_4,x_5)\mapsto(x_1,x_2,x_3,x_4,x_5,x_0).
\]
It has order six and \(ROT^3=S\), where \(S\) exchanges lower and upper trigram slots.

**Historical boundary:** the Mawangdui upper/lower orders determine the historically grounded labels and K'un sector partition. The cyclic line shift is an additional mathematical operator on the six line positions; it is not asserted to be a named traditional Mawangdui operation.

## Exact sector transition

The line shift does not preserve the K'un partition. Its exact source-to-target counts are:

| Source sector | Reference | Lower | Upper | Mixed |
|---|---:|---:|---:|---:|
| Reference (1) | 1 | 0 | 0 | 0 |
| Lower-only (7) | 0 | 3 | 1 | 3 |
| Upper-only (7) | 0 | 1 | 3 | 3 |
| Mixed (49) | 0 | 3 | 3 | 43 |

Thus 43 of the 49 mixed states remain mixed; six cross into one of the axial sectors. K'un/K'un and Qian/Qian are the two fixed hexagrams.

## Nine regular orbits and their sector profiles

The \(C_6=\langle ROT\rangle\) action on the 64 states has orbit-size distribution \(1^2,2^1,3^2,6^9\). Every six-state orbit is a free transitive \(C_6\)-set, hence its six-dimensional permutation subspace is one copy of the real regular representation.

For each six-orbit, the audit records the intersection profile \((n_{ref},n_{lower},n_{upper},n_{mixed})\).

| Orbit class | Number of orbits | Profile |
|---|---:|---:|
| Purely axial | 1 | \((0,3,3,0)\) |
| Axial/mixed | 1 | \((0,2,2,2)\) |
| Mostly mixed | 2 | \((0,1,1,4)\) |
| Entirely mixed | 5 | \((0,0,0,6)\) |

The unique purely axial orbit is
\[
\begin{aligned}
(K'un,Gen)&\to(Zhen,K'un)\to(Kan,K'un)\\
&\to(Gen,K'un)\to(K'un,Zhen)\to(K'un,Kan)\to(K'un,Gen).
\end{aligned}
\]
It contains three lower-only and three upper-only states, with no mixed state and no reference state. It is the unique regular orbit lying entirely in the union of the two seven-element axial sectors.

This gives a principled **sector-based selection rule**: among the nine regular copies, select the unique one with zero mixed-sector intersection. It is canonical relative to the chosen K'un reference and lower/upper factor distinction. It does not claim that the other eight copies are mathematically invalid.

## Real isotypic decomposition

The orbit decomposition gives the real \(C_6\)-isotypic multiplicities exactly:
\[
\mathbb R^{64}\!\downarrow_{C_6}
=14\,\mathbf1\oplus10\,\mathrm{sign}
\oplus9\,W_{60^\circ}\oplus11\,W_{120^\circ}.
\]
The dimensions add to \(14+10+18+22=64\). The nine regular orbits each contribute one copy of all four real irreducibles; the shorter orbits account for the additional trivial, sign, and \(120^\circ\) components.

## Metric and the \(\kappa_7\) bridge

Equip \(\mathbb R^{64}\) with the standard permutation-space inner product, for which the 64 state vectors are orthonormal. Each six-orbit subspace then has an orthonormal orbit basis
\[
\delta_h,\delta_{ROT h},\ldots,\delta_{ROT^5h},
\]
and \(ROT\) acts by the regular six-cycle.

On the number-field side, the six real primitive idempotents of \(K\otimes_{\mathbb Q}\mathbb R\), where \(K=\mathbb Q(\kappa_7)\), are orthonormal for the trace pairing and are permuted by the Galois generator. Consequently, any one of the nine free hexagram orbits admits a real, metric-preserving, \(C_6\)-equivariant identification with this idempotent basis, once the generator orientation and a starting point are fixed.

The unique purely axial orbit supplies a natural sector-based choice among the nine. There remain six cyclic phase choices for matching the first idempotent to a state; reversing the chosen generator is the orientation convention \(\tau\leftrightarrow\tau^{-1}\).

This establishes an isometric representation-level embedding. It does **not** by itself prove that the transported multiplication operator \(m_{\kappa_7}\), its conjugates, a discrete Hodge star, or a full 64-state differential complex are compatible with any independently specified hexagram incidence geometry. In particular, \(m_{\kappa_7}\) is not invariant under Galois conjugation:
\[
\sigma m_{\kappa_7}\sigma^{-1}=m_{\sigma(\kappa_7)}.
\]
The next test is therefore to transport \(m_{\kappa_7}\) along the selected axial orbit and check the resulting six diagonal eigenvalues, their cyclic conjugacy, and compatibility with any proposed incidence/Hodge data.

## Reproducibility

Run the audit script at audits/hexagram_mawangdui_c6_audit.py. It prints all nine free orbits, asserts their sector-profile multiplicities, certifies the unique purely axial orbit, checks \(ROT^3=S\), and derives the real isotypic multiplicities from the exact orbit counts.
