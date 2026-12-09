# Mawangdui ordered-trigram action: exact finite audit

## Historical input

Shin Hyeon, *Aspects of the Study of the Confucian Classics during the Han*, figure 2, gives the two Mawangdui trigram orders:

- Upper trigram (column) order: \((Qian,Gen,Kan,Zhen,Kun,Dui,Li,Xun)\).
- Lower trigram (row) order: \((Qian,Kun,Gen,Dui,Kan,Li,Zhen,Xun)\).

The same pair of orders is independently reproduced in the Brill chapter *The Zhou Changes: Received Text and Early Manuscripts*. A hexagram is treated as an ordered pair \((t_{lower},t_{upper})\), not as an unordered pair.

The relative coordinate permutation, upper-list position to lower-list position, is
\[
p=(0,2,4,6,1,3,5,7)=(1\ 2\ 4)(3\ 6\ 5),
\]
with positions 0 and 7 fixed. Thus \(p\) has order 3 and cycle type \(1^2 3^2\).

**Interpretation warning.** The two lists are coordinate orderings of the same named trigrams. Their relative permutation is not automatically a physical transformation of trigram labels. Treating \(p\) as a state-space action is an additional mathematical choice, audited separately below.

## The 64 ordered states and K'un partition

With \(\mathcal T=\{Qian,Gen,Kan,Zhen,Kun,Dui,Li,Xun\}\), the state space is
\[
\mathcal H=\mathcal T\times\mathcal T,\qquad |\mathcal H|=64.
\]
Using \((Kun,Kun)\) as reference gives the exact disjoint partition
\[
\mathcal H=\{(Kun,Kun)\}
\sqcup ((\mathcal T\setminus\{Kun\})\times\{Kun\})
\sqcup (\{Kun\}\times(\mathcal T\setminus\{Kun\}))
\sqcup ((\mathcal T\setminus\{Kun\})^2),
\]
of sizes \(1+7+7+49\). The two seven-element sectors are ordered and distinct.

## Manuscript sequence, not merely a matrix

The figure also marks the eight diagonal representative cells with upward arrows: each representative \((t,t)\) is moved to the head of the eight-hexagram group with fixed upper trigram \(t\). Thus the manuscript sequence is not simply a row-major traversal of the 8 by 8 matrix. The audit explicitly constructs the 64-term sequence
\[
(t,t),\quad (u_1,t),\ldots,(u_7,t),
\]
for each upper trigram \(t\) in upper-order succession, where \(u_1,\ldots,u_7\) are the remaining lower trigrams in the lower-order succession. It asserts that all 64 ordered pairs occur exactly once and that the eight group heads are \((t,t)\).

## Exact action tests

The audit constructs several possible lifts of \(p\):

- left-factor lift \((i,j)\mapsto(p(i),j)\), order 3, cycle type \(1^{16}3^{16}\);
- right-factor lift, same order and cycle type;
- diagonal lift \((i,j)\mapsto(p(i),p(j))\), order 3, cycle type \(1^4 3^{20}\).

The diagonal lift moves the reference state \((Kun,Kun)\) into the 49-sector. Its singleton-sector transition is \(1\to49\). Thus this lift is not a K'un-centred symmetry.

Combining the diagonal lift with factor swap gives a permutation of order 6, but its cycle type is
\[
1^2 2^1 3^2 6^9,
\]
not the regular six-cycle action on six direction labels. More specifically, the K'un reference state lies on a 3-cycle under this lift, while the lift has nine other 6-cycles. An order-six permutation can therefore be manufactured on the 64-cell grid, but the reference configuration is not in one of its regular six-point orbits; it does not establish the desired K'un-centred \(C_6\) representation or preserve the K'un decomposition.

## Trigram transformations

The audit implements the standard line-level operations on trigram bit patterns (bits written bottom-to-top):

- factor swap \(S(a,b)=(b,a)\);
- yin-yang complement \(C(a,b)=(\bar a,\bar b)\);
- six-line reversal \(R(a,b)=(rev(b),rev(a))\).

As permutations of the 64 ordered states, these are commuting involutions. The generated group is
\[
\langle S,C,R\rangle\cong C_2^3,\qquad |\langle S,C,R\rangle|=8.
\]
It has no element of order 6. Swap and six-line reversal exchange the two 7-sectors while fixing the singleton and 49-sector. Complement sends \((Kun,Kun)\) to \((Qian,Qian)\), so it does not preserve the K'un partition.

## Conclusion and boundary

**Exact finite result:** the Mawangdui coordinate-order discrepancy is an order-three permutation with cycle type \(1^2 3^2\). The natural line operations \(S,C,R\) generate \(C_2^3\), not \(C_6\). A formal order-six lift exists by composing the diagonal order-three lift with factor swap, but it is not regular and is not K'un-centred.

Therefore the historical input supplies a well-defined 64-state ordered-pair set and a meaningful K'un partition, but it does **not** by itself supply the regular \(C_6\) action needed to identify the \(\kappa_7\) Galois representation. No Q6 adjacency, 6D cube geometry, Hodge compatibility, or extension of \(T_{dir}\) is claimed. Those require an independently specified state-space operator.

## Reproducibility

Run the script at audits/mawangdui_ordered_trigram_action.py. It uses only the Python standard library and asserts all finite permutation identities exactly.
